from prefect import task
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import numpy as np

@task(log_prints=True)
def train_kmeans(df, n_clusters=3, random_state=42):
    try:

        n_samples = len(df)

        if n_samples < n_clusters:
            n_clusters = n_samples
            print(f"Pocos datos: usando n_clusters={n_clusters}")

        print(f"Entrenando KMeans con n_clusters={n_clusters}, random_state={random_state} y {n_samples} muestras")

        # Entrenamiento del modelo
        kmeans = KMeans(n_clusters=n_clusters, random_state=random_state)
        labels = kmeans.fit_predict(df)
        inertia = kmeans.inertia_

        # Silhouette score solo si hay más de 1 cluster y menos que el número de muestras
        if 1 < len(set(labels)) < len(df):
            sil_score = silhouette_score(df, labels)
        else:
            sil_score = None

        # Distribución de tamaño de clusters
        unique, counts = np.unique(labels, return_counts=True)
        cluster_sizes = dict(zip(unique, counts))
        min_cluster_size = min(counts)
        print(f"Inertia: {inertia}")
        print(f"Silhouette score: {sil_score}")
        print(f"Cluster sizes: {cluster_sizes}")

        return {
            "model": kmeans,
            "labels": labels,
            "inertia": inertia,
            "silhouette": sil_score,
            "cluster_sizes": cluster_sizes,
            "min_cluster_size": min_cluster_size,
            "data": df,
            "n_samples": n_samples,
        }
    except Exception as e:
        print(f"Error en train_kmeans: {e}")
        raise
