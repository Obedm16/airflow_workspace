from datetime import datetime
import pendulum

from airflow import DAG
from airflow.providers.snowflake.operators.snowflake import SnowflakeOperator
from airflow.providers.smtp.operators.smtp import EmailOperator


with DAG(
    dag_id="load_profit_uk",
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    schedule="0 21 * * *",
    catchup=False,
) as dag:

    load_table = SnowflakeOperator(
        task_id="load_table",
        sql="select 1",
        snowflake_conn_id="snowflake_conn",
    )

    send_email = EmailOperator(
        task_id="send_email",
        to="{{ var.value.get('support_email') }}",
        subject="UK profit table load - Successful",
        html_content="UK Sales table to Profit table Load Completed",
    )

    load_table >> send_email