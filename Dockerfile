FROM python:3.10-slim

WORKDIR /app

COPY docker_version_exporter.py .

RUN pip install flask prometheus_client

EXPOSE 9123

CMD ["python", "docker_version_exporter.py"]
