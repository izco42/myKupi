from prefect import flow

run_train = flow.from_source(
    source="/app",
    entrypoint="train_pipeline/run.py:run_train"
)

run_predict = flow.from_source(
    source="/app",
    entrypoint="predict_pipeline/run.py:run_predict"
)

train_deploy = run_train.to_deployment(
    name="train-deployment",
    description="Entrenamiento del modelo",
    tags=["training"],
    parameters={"days": 30, "n_clusters": 4, "random_state": 42},
    work_pool_name="default-process-pool",
    work_queue_name="default"
)

predict_deploy = run_predict.to_deployment(
    name="predict-deployment",
    description="Predicción del modelo",
    tags=["prediction"],
    parameters={
        "days": 30,
        "number_of_coupons": 1,
        "expiration_days": 4,
        "percentage_off": 0.4,
        "incentive_percentage": 0.8
    },
    work_pool_name="default-process-pool",
    work_queue_name="default"
)

#run this file manually

if __name__ == "__main__":
    print("Ejecutando serve_flows.py")

    train_deploy.apply()
    print("Deployment 'train-deployment' registrado ")

    predict_deploy.apply()
    print("Deployment 'predict-deployment' registrado ")

