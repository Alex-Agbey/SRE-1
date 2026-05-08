from flask import Flask, jsonify, request
from prometheus_client import Counter, Histogram, generate_latest
import logging
import random
import time

# Configure structured logging
logging.basicConfig(
    format='%(asctime)s level=%(levelname)s service=sample-app %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Prometheus Metrics
REQUEST_COUNT = Counter('http_requests_total', 'HTTP Requests', ['method', 'endpoint', 'status_code'])
REQUEST_LATENCY = Histogram('http_request_duration_seconds', 'Latency', ['endpoint'])

@app.before_request
def start_timer():
    request.start_time = time.time()

@app.after_request
def record_metrics(response):
    duration = time.time() - request.start_time
    REQUEST_COUNT.labels(request.method, request.path, response.status_code).inc()
    REQUEST_LATENCY.labels(request.path).observe(duration)
    logger.info(f"method={request.method} path={request.path} "
                f"status={response.status_code} duration={duration:.3f}s")
    return response

@app.route('/api/items')
def get_items():
    # Simulate occasional errors (5% of requests)
    if random.random() < 0.05:
        logger.error("Database connection failed", extra={"error_code": "DB_TIMEOUT"})
        return jsonify({"error": "Internal Server Error"}), 500
    
    # Simulate variable latency (50-300ms)
    time.sleep(random.uniform(0.05, 0.3))
    return jsonify({"items": ["item1", "item2", "item3"]})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': 'text/plain'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
