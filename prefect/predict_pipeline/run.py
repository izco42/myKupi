from prefect import flow
from predict_pipeline.tasks.extract import get_data
from predict_pipeline.tasks.transform import transform
from predict_pipeline.tasks.predict import predict_clusters
from predict_pipeline.tasks.postprocess import postprocess_clusters
from predict_pipeline.tasks.apply_bussines_logic import apply_bl
from predict_pipeline.tasks.send_data import send_data
from predict_pipeline.tasks.calculate_revenue import calculate_revenue


@flow(log_prints=True)
def run_predict(days: int = 30 , number_of_coupons: int = 3 , expiration_days: int = 4 , percentage_off: float = .40, incentive_percentage: float = .80):
    
    #calculamos revenue como primer paso 
    calculate_revenue()


    data = get_data(days)
    transformed_data, scaler = transform(data)
    pred = predict_clusters(transformed_data)
    result = postprocess_clusters(pred['df_scaled'], pred['labels'], scaler)
    data = apply_bl(result)
    send_data(data , number_of_coupons, expiration_days, percentage_off, incentive_percentage)
    # print("Pipeline de predicción completado.")
