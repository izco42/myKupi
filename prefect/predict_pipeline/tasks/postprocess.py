from prefect import task
import pandas as pd

@task(log_prints=True)
def postprocess_clusters(df_scaled: pd.DataFrame, labels, scaler):
    try:
        df_descaled = pd.DataFrame(scaler.inverse_transform(df_scaled),
                                   columns=df_scaled.columns,
                                   index=df_scaled.index)
        df_descaled['cluster'] = labels
        print("Datos desescalados listos para métricas de negocio.")
        return df_descaled

    except Exception as e:
        print(f"Error en postprocess_clusters: {e}")
        raise