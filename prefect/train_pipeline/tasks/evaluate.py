from prefect import task
from mlflow import MlflowClient


@task(log_prints=True)
def evaluate_model(new_model_info, experiment_name="KMeansClustering", alias="champion"):
    """
    Evalúa un nuevo modelo contra el modelo actual con alias dado.
    """
    try:
        print(f"Evaluando modelo: {new_model_info}")
        client = MlflowClient()

        # Buscar modelo actual por alias
        try:
            prod_model = client.get_model_version_by_alias(experiment_name, alias)
            prod_run = client.get_run(prod_model.run_id)
            prod_metrics = prod_run.data.metrics
        except Exception:
            prod_model = None
            prod_metrics = {}
            print("No existe aún un modelo champion (primer registro).")

        # Métricas del nuevo modelo
        new_run = client.get_run(new_model_info["run_id"])
        new_metrics = new_run.data.metrics

        if prod_model is None:
            # Primer modelo → debe promoverse
            print("Primer modelo registrado, promoviendo automáticamente.")
            return {
                "promote": True,
                "prod_model_version": None,
                "new_run_id": new_model_info["run_id"],
                "new_version": new_model_info["version"],
                "experiment_name": experiment_name,
                "alias": alias,
            }
        #obtener metricas
        inertia_better = new_metrics.get("inertia", float("inf")) < prod_metrics.get("inertia", float("inf"))
        silhouette_better = new_metrics.get("silhouette", 0) > prod_metrics.get("silhouette", 0)
        n_users_new = int(new_metrics.get("n_users", 0))
        n_users_prod = int(prod_metrics.get("n_users", 0))

        prod_inertia = prod_metrics.get("inertia", 1)
        new_inertia = new_metrics.get("inertia", 1)
        
        if prod_inertia == 0 and new_inertia == 0:
            inertia_ratio = 1.0  # Ambos son 0, se consideran iguales
        elif prod_inertia == 0:
            inertia_ratio = float("inf")  # Modelo anterior trivial, nuevo peor
        else:
            inertia_ratio = new_inertia / prod_inertia
        silhouette_diff = new_metrics.get("silhouette", 0) - prod_metrics.get("silhouette", 0)

        # Regla 1: Promueve si el nuevo modelo tiene mejores métricas
        if inertia_better and silhouette_better:
            print("Promoviendo modelo: mejores métricas (inertia y silhouette)")
            promote = True
        # Regla 2: Promueve si el nuevo modelo tiene más usuarios y sus métricas son comparables
        elif n_users_new > n_users_prod and inertia_ratio <= 1.05 and silhouette_diff >= -0.05:
            print("Promoviendo modelo: más usuarios y métricas comparables")
            promote = True
        # Regla 3: Promueve si el modelo anterior no tiene silhouette y el nuevo sí (sin importar n_users)
        elif "silhouette" not in prod_metrics and "silhouette" in new_metrics:
            print("Promoviendo modelo: el anterior no tenía silhouette y el nuevo sí")
            promote = True
        else:
            print("No se promueve el modelo: no cumple ninguna regla de promoción")
            promote = False

        return {
            "promote": promote,
            "prod_model_version": prod_model.version,
            "new_run_id": new_model_info["run_id"],
            "new_version": new_model_info["version"],
            "experiment_name": experiment_name,
            "alias": alias,
        }

    except Exception as e:
        print(f"Error en evaluate_model: {e}")
        raise