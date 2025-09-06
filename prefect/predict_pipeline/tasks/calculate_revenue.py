from prefect import task
import requests

import requests
from prefect import task

@task(log_prints=True, retries=3, retry_delay_seconds=10)
def calculate_revenue():
    url = "http://user_service:8000/revenue/calculate"
    try:
        response = requests.post(url, timeout=30)
        response.raise_for_status()
        data = response.json()
        print(f"✅ Revenue calculation successful: {data}")

    except requests.RequestException as e:
        print(f"❌ Revenue request error (ignored): {e}")

    except Exception as err:
        print(f"⚠️ Unexpected error in revenue task (ignored): {err}")

