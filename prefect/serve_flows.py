from predict_pipeline.run import run_predict
from train_pipeline.run import run_train
from prefect import serve

if __name__ == "__main__":
  
    train_deploy = run_train.to_deployment(
        name="train-deployment",
        tags=["training"],
        description="Entrenamiento del modelo",
        parameters={"days": 30, "n_clusters": 4, "random_state": 42},
    )
    predict_deploy = run_predict.to_deployment(
        name="predict-deployment",
        tags=["prediction"],
        description="Predicción del modelo",
        parameters={"days": 30 , "number_of_coupons": 3 , "expiration_days": 4 , "percentage_off": .40, "incentive_percentage": .80},
    )

    serve(train_deploy, predict_deploy, pause_on_shutdown=True)