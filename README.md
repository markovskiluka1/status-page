<<<<<<< HEAD
# Service Status Monitor (Main Version)
=======
# Service Status Monitor (Branch Version)
>>>>>>> conflict-demo

Automated uptime and response-time monitoring stack built with Python, PostgreSQL 17, Docker Compose, Grafana, and GitHub Actions CI/CD.

## Architecture

- **Checker (app/checker.py)**: Periodically sends HTTP requests to configured endpoints (https://github.com, https://finki.ukim.mk) and records availability and response latency in PostgreSQL.
- **Database (db)**: PostgreSQL 17 container initialized via db/init.sql with persistent storage (dbdata).
- **Visualization (grafana)**: Grafana dashboard connected to PostgreSQL displaying live response-time time series.
- **CI/CD (.github/workflows/ci.yml)**: Runs ruff linting and pytest unit tests on every push/PR, and builds & pushes the Docker image to GitHub Container Registry (ghcr.io) on merges to main.

## Quick Start

1. Create a .env file in the project root with: DB_PASSWORD=StatusPass2026
2. Start all services with: docker compose up -d --build
3. Open Grafana at http://localhost:3000 (default credentials: admin / admin).

## Dashboard Preview

![Grafana Dashboard](grafana.png)
