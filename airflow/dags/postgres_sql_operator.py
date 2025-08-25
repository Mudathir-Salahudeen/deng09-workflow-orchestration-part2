from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

default_args = {
    'owner': 'Deeptech',
    'retries': 5,
    'retry_delay': timedelta(minutes=5)
}

with DAG(
    dag_id='dags_with_postgres_operator_version2',
    default_args=default_args,
    start_date=datetime(2025, 8, 13),
    schedule='@once',   
    catchup=False                
) as dag:
    
    task1 = SQLExecuteQueryOperator(
        task_id = "create_postgres_table",
        conn_id = "postgres_localhost",
        sql = """
            CREATE TABLE IF NOT EXISTS new_dags_table(
            dt DATE,
            dag_id VARCHAR,
            PRIMARY KEY(dt, dag_id)
            )
            """
    )
    task2 = SQLExecuteQueryOperator(
        task_id = "insert_into_table",
        conn_id = "postgres_localhost",
        sql = """
             INSERT INTO new_dags_table (dt, dag_id) values ('{{ ds }}', '{{dag.dag_id}}')   
            """
    )

    # task1 >> task2

        # Task 3: Create students table
    create_students_table = SQLExecuteQueryOperator(
        task_id='create_students_table',
        conn_id='postgres_localhost',
        sql="""
            CREATE TABLE IF NOT EXISTS students (
                id SERIAL PRIMARY KEY,
                first_name VARCHAR(100),
                last_name VARCHAR(100),
                age INT
            );
        """
    )

     # Task 4: Insert 10  students
    insert_students = SQLExecuteQueryOperator(
        task_id='insert_students',
        conn_id='postgres_localhost',
        sql="""
            INSERT INTO students (first_name, last_name, age) VALUES
            ('Aisha', 'Abdullahi', 20),
            ('John', 'Okafor', 21),
            ('Fatima', 'Usman', 22),
            ('Mary', 'Chukwu', 23),
            ('Ahmed', 'Suleiman', 24),
            ('Grace', 'Oladipo', 25),
            ('Musa', 'Ibrahim', 26),
            ('David', 'Emeka', 27),
            ('Khadija', 'Bello', 28),
            ('Joseph', 'Balogun', 29);
        """
    )

    # Task 5: Drop student table after insertion
    delete_students_table = SQLExecuteQueryOperator(
        task_id='delete_students_table',
        conn_id='postgres_localhost',
        sql="""
            DROP TABLE IF EXISTS students; 
        """
    )

    # create_students_table >> insert_students
    delete_students_table


























    # task2 = SQLExecuteQueryOperator(
    #     task_id='insert_into_table',
    #     conn_id='postgres_localhost',
    #     sql="""
    #         insert into dags_table (dt, dag_id) values ('{{ ds }}', '{{ dag.dag_id }}')
    #     """
    # )


        # Task 1: Create students table
    # create_students_table = SQLExecuteQueryOperator(
    #     task_id='create_students_table',
    #     conn_id='postgres_localhost',
    #     sql="""
    #         CREATE TABLE IF NOT EXISTS ade (
    #             id SERIAL PRIMARY KEY,
    #             first_name VARCHAR(100),
    #             last_name VARCHAR(100),
    #             age INT
    #         );
    #     """
    # )
    # # Task 2: Insert 10 realistic students
    # insert_students = SQLExecuteQueryOperator(
    #     task_id='insert_students',
    #     conn_id='postgres_localhost',
    #     sql="""
    #         INSERT INTO ade (first_name, last_name, age) VALUES
    #         ('Aisha', 'Abdullahi', 20),
    #         ('John', 'Okafor', 21),
    #         ('Fatima', 'Usman', 22),
    #         ('Mary', 'Chukwu', 23),
    #         ('Ahmed', 'Suleiman', 24),
    #         ('Grace', 'Oladipo', 25),
    #         ('Musa', 'Ibrahim', 26),
    #         ('David', 'Emeka', 27),
    #         ('Khadija', 'Bello', 28),
    #         ('Joseph', 'Balogun', 29);
    #     """
    # )

    # create_students_table >> insert_students

    