# HTTPBin Test Automation Project

A comprehensive test automation framework for testing [httpbin.org](https://httpbin.org) API endpoints, integrated with Kafka for event processing and Prometheus/Grafana for monitoring.

## Project Overview

This project provides:
- Automated API testing for httpbin.org endpoints
- Kafka integration for test event processing
- Prometheus metrics collection and Grafana dashboards
- Dockerized test environment

## Prerequisites

- Docker and Docker Compose
- Python 3.9+


## Quick Start
`docker compose up -d` # Start all services


### Start the infrastructure
docker-compose up -d httpbin zookeeper kafka pushgateway prometheus grafana

### Run tests
docker-compose up test_runner

### View results
docker-compose logs test_runner


## Services Overview

| Service | Port | Purpose |
|---------|------|---------|
| httpbin | 80 | Test API endpoints |
| Zookeeper | 2181 | Kafka coordination |
| Kafka | 9092 | Message brokering |
| Pushgateway | 9091 | Metrics collection |
| Prometheus | 9090 | Metrics storage & querying |
| Grafana | 3000 | Metrics visualization |
| Test Runner | - | Automated test execution |

## Access Services

- **httpbin**: http://localhost
- **Prometheus**: http://localhost:9090
- **Grafana**: http://localhost:3000 (default credentials: admin/admin)
- **Pushgateway**: http://localhost:9091

## local tests run
`pytest -s -v tests/ --alluredir=report`