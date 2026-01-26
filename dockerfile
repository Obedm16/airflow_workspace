FROM apache/airflow:latest

USER root

RUN apt-get update --allow-releaseinfo-change \
    && apt-get install -y --no-install-recommends git \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

USER airflow

# COPY requirements.txt /tmp/requirements.txt
# RUN pip install -r /tmp/requirements.txt