from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime, timedelta
import requests

def print_welcome():
    print("Welcome to Airflow!")

def print_date():
    print(f"Today is {datetime.today().date()}")

def print_random_quote():
    try:
        response = requests.get("https://zenquotes.io/api/random")
        data = response.json()  # This is a list
        if data and isinstance(data, list):
            quote = data[0].get("q", "No quote available")
            author = data[0].get("a", "Unknown")
        else:
            quote = "No quote available"
            author = "Unknown"
    except Exception as e:
        quote = f"No quote available: {e}"
        author = "Unknown"

    print(f'Quote of the day: "{quote}" — {author}')


default_args = {
    "start_date": datetime(2025, 12, 8),  # pick a fixed start date
}

with DAG(
    dag_id="welcome_dag",
    default_args=default_args,
    schedule="@daily",  # replace schedule_interval
    catchup=False,
) as dag:

    print_welcome_task = PythonOperator(
        task_id="print_welcome",
        python_callable=print_welcome,
    )

    print_date_task = PythonOperator(
        task_id="print_date",
        python_callable=print_date,
    )

    print_random_quote_task = PythonOperator(
        task_id="print_random_quote",
        python_callable=print_random_quote,
    )

    print_welcome_task >> print_date_task >> print_random_quote_task
