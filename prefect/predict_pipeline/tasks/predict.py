from prefect import task
import mlflow.sklearn
from mlflow import MlflowClient
import pandas as pd

@task(log_prints=True)
def predict_clusters(df_scaled: pd.DataFrame, model_name: str = "KMeansClustering", alias: str = "champion"):

    try:
        client = MlflowClient()

        # Obtener info del modelo por alias
        model_info = client.get_model_version_by_alias(model_name, alias)
        print(f"Cargando modelo '{model_name}' versión {model_info.version} con alias '{alias}'")


        model_uri = f"models:/{model_name}@{alias}"
        kmeans_model = mlflow.sklearn.load_model(model_uri)

        # Predecir clusters
        labels = kmeans_model.predict(df_scaled)
        print(f"Predicción completa, {len(labels)} registros clasificados en clusters.")

        return {'labels': labels, 'df_scaled': df_scaled}

    except Exception as e:
        print(f"Error en predict_clusters: {e}")
        raise


