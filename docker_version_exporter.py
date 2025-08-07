from flask import Flask, Response
from prometheus_client import Gauge, generate_latest
import subprocess
import os

app = Flask(__name__)

# Define Prometheus metrics
docker_version_metric = Gauge('docker_version', 'Docker Engine version', ['version'])
compose_version_metric = Gauge('docker_compose_version', 'Docker Compose version', ['version'])

@app.route('/metrics')
def metrics():
    try:
        docker_ver = subprocess.check_output(
            ['docker', 'version', '--format', '{{.Server.Version}}'],
            stderr=subprocess.DEVNULL
        ).decode().strip()
    except Exception:
        docker_ver = "unknown"

    try:
        compose_ver = subprocess.check_output(
            ['docker', 'compose', 'version', '--short'],
            stderr=subprocess.DEVNULL
        ).decode().strip()
    except:
        try:
            compose_ver = subprocess.check_output(
                ['docker-compose', 'version', '--short'],
                stderr=subprocess.DEVNULL
            ).decode().strip()
        except:
            compose_ver = "unknown"

    # Clear and update metrics
    docker_version_metric.clear()
    compose_version_metric.clear()
    docker_version_metric.labels(version=docker_ver).set(1)
    compose_version_metric.labels(version=compose_ver).set(1)

    return Response(generate_latest(), mimetype='text/plain')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=9123)
