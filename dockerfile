FROM apache/airflow:latest

USER airflow

# Copy requirements.txt into container
COPY requirements.txt /requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r /requirements.txt


 