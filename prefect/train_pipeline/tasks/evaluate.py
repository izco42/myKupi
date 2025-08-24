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
            return {
                "promote": True,
                "prod_model_version": None,
                "new_run_id": new_model_info["run_id"],
                "new_version": new_model_info["version"],
                "experiment_name": experiment_name,
                "alias": alias,
            }

        # Comparar métricas
        inertia_better = new_metrics.get("inertia", float("inf")) < prod_metrics.get("inertia", float("inf"))
        silhouette_better = new_metrics.get("silhouette", 0) > prod_metrics.get("silhouette", 0)
        promote = inertia_better and silhouette_better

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