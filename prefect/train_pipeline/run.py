from prefect import flow
from train_pipeline.tasks.extract import get_data
from train_pipeline.tasks.transform import transform
from train_pipeline.tasks.train import train_kmeans
from train_pipeline.tasks.register import register_kmeans
from train_pipeline.tasks.evaluate import evaluate_model
from train_pipeline.tasks.deploy import deploy_model

@flow(log_prints=True)
def run_train(days: int = 30, n_clusters: int = 4, random_state: int = 42):
    data = get_data(days)
    transformed_data = transform(data)
    train_results = train_kmeans(transformed_data, n_clusters=n_clusters, random_state=random_state)
    new_model_info = register_kmeans(train_results)
    eval_result = evaluate_model(new_model_info)
    deploy_model(eval_result)



