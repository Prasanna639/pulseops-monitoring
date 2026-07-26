# PulseOps Monitoring Project

PulseOps is a simple monitoring project that demonstrates how to monitor a containerized FastAPI application using Prometheus, Grafana, and cAdvisor.

The project collects application and container metrics, displays them through Grafana dashboards, and detects when the application becomes unavailable.

## Technologies Used

* Python
* FastAPI
* Docker
* Docker Compose
* Prometheus
* Grafana
* cAdvisor
* PromQL

## Project Structure

```text
pulseops-monitoring/
├── app/
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── monitoring/
│   └── prometheus/
│       ├── prometheus.yml
│       └── rules/
│           └── alerts.yml
├── docs/
│   └── screenshots/
├── compose.yaml
└── README.md
```

## Application Endpoints

| Endpoint          | Purpose                                 |
| ----------------- | --------------------------------------- |
| `/`               | Confirms the application is running     |
| `/health`         | Provides the application health status  |
| `/simulate-error` | Generates an intentional HTTP 500 error |
| `/metrics`        | Exposes Prometheus metrics              |
| `/docs`           | Displays FastAPI API documentation      |

## What I Learned

Through this project, I learned how to:

* Instrument a Python application with custom Prometheus metrics
* Run multiple services using Docker Compose
* Configure Prometheus scrape targets
* Connect Grafana with Prometheus
* Create Grafana monitoring panels
* Monitor Docker container CPU and memory usage
* Write Prometheus alerting rules
* Simulate application failure and recovery

## Screenshots

### Project and Application

![Project Structure](docs/screenshots/01-project-structure.png)
![API Endpoints](docs/screenshots/02-api-endpoints.png)
![Health Check](docs/screenshots/03-health-check.png)
![Application Metrics](docs/screenshots/04-application-metrics.png)

### Docker and Compose

![Docker Image Build](docs/screenshots/05-docker-image-build.png)
![Running Docker Container](docs/screenshots/06-running-docker-container.png)
![Container Logs](docs/screenshots/07-container-logs.png)
![Compose Services](docs/screenshots/08-compose-services.png)

### Prometheus and Grafana

![Prometheus Target Up](docs/screenshots/09-prometheus-target-up.png)
![Application Up Query](docs/screenshots/10-application-up-query.png)
![Prometheus Request Metrics](docs/screenshots/11-prometheus-request-metrics.png)
![Grafana Compose Service](docs/screenshots/12-grafana-compose-service.png)
![Grafana Application Up](docs/screenshots/13-grafana-application-up.png)
![First Grafana Dashboard](docs/screenshots/14-first-grafana-dashboard.png)
![Grafana Error Query](docs/screenshots/15-grafana-error-query.png)

### Traffic and Container Monitoring

![Request Traffic Graph](docs/screenshots/16-request-traffic-graph.png)
![Traffic by Endpoint](docs/screenshots/17-traffic-by-endpoint.png)
![cAdvisor Interface](docs/screenshots/18-cadvisor-interface.png)
![cAdvisor Prometheus Target](docs/screenshots/19-cadvisor-prometheus-target.png)
![Container Memory Metric](docs/screenshots/20-container-memory-metric.png)
![Container Resource Dashboard](docs/screenshots/21-container-resource-dashboard.png)

### Alerts and Alerts Rules

![Alert Rule Loaded](docs/screenshots/22-alert-rule-loaded.png)
![Application Target Down](docs/screenshots/23-application-target-down.png)
![Application Down Alert](docs/screenshots/24-application-down-alert-firing.png)


