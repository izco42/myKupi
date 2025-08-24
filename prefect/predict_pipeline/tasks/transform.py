from prefect import task
import pandas as pd
from sklearn.preprocessing import StandardScaler

@task(log_prints=True)
def transform(data: dict):
    try:
        try:
            df = pd.DataFrame.from_dict(data, orient='index')
            print("DataFrame original:")
            print(df.head())
        except Exception as e_df:
            print(f"Error al convertir a DataFrame: {e_df}")
            raise
        try:
            scaler = StandardScaler()
            df_scaled = pd.DataFrame(scaler.fit_transform(df), columns=df.columns, index=df.index)
            print("DataFrame normalizado:")
            print(df_scaled.head())
        except Exception as e_scaler:
            print(f"Error al normalizar los datos: {e_scaler}")
            raise
        
        return df_scaled , scaler
    except Exception as e:
        print(f"Error general en transform: {e}")
        raise