from mlflow.tracking import MlflowClient
from prefect import task


task(log_prints=True)
def deploy_model(evaluation_result):
    try:
        client = MlflowClient()

        if evaluation_result["promote"]:
            client.set_registered_model_alias(
                name=evaluation_result["experiment_name"],
                alias=evaluation_result["alias"],
                version=evaluation_result["new_version"]
            )
            print(f"Alias '{evaluation_result['alias']}' reasignado a la versión {evaluation_result['new_version']}.")
            return {"deployed": True, "version": evaluation_result["new_version"]}
        else:
            print("El modelo actual sigue siendo mejor. No se reasigna alias.")
            return {"deployed": False, "version": evaluation_result["prod_model_version"]}

    except Exception as e:
        print(f"Error en deploy_model: {e}")
        raise
