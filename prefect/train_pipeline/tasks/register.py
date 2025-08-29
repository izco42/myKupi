import os
import numpy as np
import mlflow
import mlflow.sklearn
from mlflow.tracking import MlflowClient
from mlflow.models import infer_signature
from prefect import task


@task(log_prints=True)
def register_kmeans(results, experiment_name="KMeansClustering"):


    try:
        tracking_uri = os.getenv("MLFLOW_TRACKING_URI", "http://mlflow:5000")
        mlflow.set_tracking_uri(tracking_uri)
        mlflow.set_experiment(experiment_name)

        kmeans = results["model"]

        # Iniciamos un run en MLflow
        with mlflow.start_run() as run:
            # === Log de parámetros ===
            mlflow.log_param("n_clusters", int(kmeans.n_clusters))
            mlflow.log_param("random_state", int(kmeans.random_state))

            # === Log de métricas ===
            mlflow.log_metric("inertia", float(results["inertia"]))
            if results["silhouette"] is not None:
                mlflow.log_metric("silhouette", float(results["silhouette"]))
            mlflow.log_metric("min_cluster_size", float(results["min_cluster_size"]))
            mlflow.log_metric("n_samples", int(results["n_samples"]))
            for cluster, size in results["cluster_sizes"].items():
                mlflow.log_metric(f"cluster_{int(cluster)}_size", float(size))

            # === Guardar etiquetas como artefacto ===
            np.save("labels.npy", results["labels"])
            mlflow.log_artifact("labels.npy")

            # === Tag descriptivo ===
            mlflow.set_tag("Training Info", "Registro de modelo KMeans con métricas")

            # === Firma del modelo (opcional en clustering, pero útil para servirlo) ===
            signature = infer_signature(results["data"], kmeans.predict(results["data"]))

            # === Log y registrar modelo en el registry ===
            model_info = mlflow.sklearn.log_model(
                sk_model=kmeans,
                artifact_path="model",
                signature=signature,
                registered_model_name=experiment_name,  # importante
            )

            print(f"Modelo registrado en MLflow Registry: {experiment_name}")
            print(f"Run ID: {run.info.run_id}")
            print(f"Model URI: {model_info.model_uri}")

            client = MlflowClient()
            versions = client.search_model_versions(f"name='{experiment_name}'")
            version = next(int(v.version) for v in versions if v.run_id == run.info.run_id)


            return {"run_id": run.info.run_id, 
                    "model_uri": model_info.model_uri,
                    "version": version}
            

    except Exception as e:
        print(f"Error en register_kmeans: {e}")
        raise
