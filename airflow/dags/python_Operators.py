from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'DeepTechReady',
    'retries': 5,
    'retry_delay': timedelta(minutes=2)
}

def say_hello():
    print("Hello, Airflow!")

def say_googbye():
    print("Goodbye, Airflow!")

def greet(name, age):
    if age < 2:
        category = "an infant"
    elif age < 18:
        category = "a child"
    else:
        category = "mature"
    print(f"Hello, {name}! You are {age} year old, and you are {category}")



with DAG(
    dag_id='learn_python_operator_v12',
    start_date = datetime(2025, 8, 20),
    schedule = "@daily",
    catchup = False,
    default_args=default_args
) as dag:
    
    task1 = PythonOperator(
        task_id = "hello_task",
        python_callable = say_hello
    )

    task2 = PythonOperator(
        task_id = "goodbye_task",
        python_callable = say_googbye
    )

    greet_task = PythonOperator (
        task_id = "greet_task",
        python_callable = greet,
        op_kwargs ={"name": "Mudathir", "age": 45 } 
    )


    task1 >> greet_task >> task2