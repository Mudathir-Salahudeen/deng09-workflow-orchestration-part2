from airflow.decorators import dag, task
from datetime import datetime

@dag(dag_id='taskflow_v0', start_date=datetime(2025, 8, 20), schedule="@daily", catchup=False)

def simple_etl():
    @task
    def extract():
        return "data"

    @task
    def transform(data):
        return data.upper()

    @task
    def load(data):
        print(f"Loading: {data}")

    raw = extract()
    transformed = transform(raw)
    load(transformed)

etl_dag = simple_etl()
