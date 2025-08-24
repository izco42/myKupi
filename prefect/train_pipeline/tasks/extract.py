from prefect import task
import requests

@task(log_prints=True, retries=3, retry_delay_seconds=10)
def get_data(days: int = 30):
    url = "http://user_service:8000/metrics/metrics" 
    params = {"days": days}
    try:
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Error fetching metrics: {e}")
            raise

        try:
            data = response.json()
        except Exception as je:
            print(f"Error decoding JSON: {je}")
            raise

        if not data:
            print("No data received from metrics endpoint.")
            raise ValueError("No data received from metrics endpoint.")
        
        print(f"Fetched {len(data)} records.")
        print(f"Fetched data: {data}")


        return data
    
    except Exception as err:
        print(f"Task failed: {err}")
        raise

