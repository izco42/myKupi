import requests
from prefect import task

@task(log_prints=True)
def send_data(data, number_of_coupons: int = 3 , expiration_days: int = 4 , percentage_off: float = .40, incentive_percentage: float = .80):

    payload = {
        "users": data.get("users", []),
        "cluster_t30_means": data.get("cluster_t30_means", {}),
        "number_of_coupons": number_of_coupons,
        "expiration_days": expiration_days,
        "percentage_off": percentage_off,
        "incentive_percentage": incentive_percentage
    }

    endpoint_url = "http://user_service:8000/metrics/metrics" 

    print(f"Enviando datos a {endpoint_url} con payload:")
    print(payload)

    try:
        response = requests.post(endpoint_url, json=payload)
        print("Datos enviados exitosamente. Respuesta del servidor:")
        print(response.json())
    except requests.exceptions.RequestException as e:
        print(f"Error al enviar datos: {e}")    


