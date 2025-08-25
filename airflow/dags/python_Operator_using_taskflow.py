from airflow.decorators import dag, task
from datetime import datetime, timedelta

default_args = {
    'owner': 'DeepTechReady',
    'retries': 5,
    'retry_delay': timedelta(minutes=2)
}

@dag(
    dag_id='learn_python_operator_v12',
    start_date=datetime(2025, 8, 20),
    schedule='@daily',
    catchup=False,
    default_args=default_args
)
def learn_python_operator():

    @task
    def say_hello():
        print("Hello, Airflow!")

    @task
    def say_goodbye():
        print("Goodbye, Airflow!")

    @task
    def greet(name: str, age: int):
        if age < 2:
            category = "an infant"
        elif age < 18:
            category = "a child"
        else:
            category = "mature"
        print(f"Hello, {name}! You are {age} years old, and you are {category}")

    # Define task execution order
    hello = say_hello()
    greet_task = greet(name="Mudathir", age=45)
    goodbye = say_goodbye()

    hello >> greet_task >> goodbye

# Instantiate the DAG
dag = learn_python_operator()
