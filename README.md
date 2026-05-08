# SRE Observability Lab: Prometheus & Grafana Stack

This project demonstrates a full-stack observability solution for a Python Flask application. It implements the **Four Golden Signals** (Latency, Traffic, Errors, and Saturation) using Prometheus and Grafana.

## 🚀 Features
- **Instrumented App:** Python Flask app using `prometheus_client`.
- **Infrastructure:** Containerized with Docker and orchestrated via Docker Compose.
- **Monitoring:** Automated scraping with Prometheus.
- **Visualization:** Pre-configured Grafana environment.
- **Structured Logging:** Standardized logs for better debugging.

## 🛠 Tech Stack
- **Languages:** Python
- **DevOps/SRE:** Docker, Prometheus, Grafana
- **Frameworks:** Flask

## 🚦 How to Run
1. Clone the repo: `git clone <your-repo-url>`
2. Start the stack: `docker compose up -d`
3. Generate traffic: `while true; do curl -s http://localhost:5000/api/items; sleep 0.5; done`
4. Access Grafana at `http://localhost:3000` (admin/admin).
