from prefect import task
import pandas as pd

@task(log_prints=True)
def apply_bl(df: pd.DataFrame):
	
	print("Datos recibidos en apply:")
	print(df)

	# Calcular la media de t30 por cluster
	cluster_t30_means = df.groupby('cluster')['t30'].mean().to_dict()

	# Construir la lista de usuarios con su cluster
	users = []
	for idx, row in df.iterrows():
		users.append({
			"user_id": str(idx),
			"cluster": int(row["cluster"])
		})

	result = {
		"users": users,
		"cluster_t30_means": {int(k): float(v) for k, v in cluster_t30_means.items()}
	}
	
	print("Resultado de negocio:")
	print(result)
	return result
