# Wisecow Application – Docker, Kubernetes & CI/CD

## Project Overview

This project containerizes the Wisecow application and deploys it on Kubernetes. It includes Docker configuration, Kubernetes manifests, a GitHub Actions CI pipeline, Python monitoring scripts, and HTTPS support using Kubernetes Ingress and TLS.

## Technologies Used

- Docker
- Kubernetes
- Minikube
- GitHub Actions
- GitHub Container Registry (GHCR)
- Python 3
- Bash
- OpenSSL
- NGINX Ingress Controller

## Project Structure

```text
accuknox-qa-trainee-assessment/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yaml
│
├── kubernetes/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
│
├── scripts/
│   ├── system_health_monitor.py
│   └── application_health_checker.py
│
├── Dockerfile
├── .gitignore
├── README.md
└── wisecow.sh
```

## 1. Docker Configuration

The Dockerfile uses Ubuntu 22.04 and installs the required dependencies:

- fortune-mod
- cowsay
- netcat-openbsd

### Build Docker Image

```bash
docker build -t wisecow:latest .
```

### Run Docker Container

```bash
docker run -d -p 4499:4499 --name wisecow-test wisecow:latest
```

### Test Application

```bash
curl http://localhost:4499
```

The application returns a random quote displayed using the CowSay utility.

## 2. Kubernetes Deployment

The application is deployed using Kubernetes Deployment and Service resources.

### Start Minikube

```bash
minikube start --driver=docker
```

### Apply Deployment

```bash
kubectl apply -f kubernetes/deployment.yaml
```

### Apply Service

```bash
kubectl apply -f kubernetes/service.yaml
```

### Verify Deployment

```bash
kubectl get deployments,pods,services
```

The deployment is configured with two replicas.

### Test Application

```bash
kubectl port-forward service/wisecow-service 8080:4499
```

In another terminal:

```bash
curl http://localhost:8080
```

## 3. GitHub Actions CI Pipeline

The GitHub Actions workflow is located at:

`.github/workflows/ci-cd.yaml`

The workflow performs the following operations:

1. Triggers on repository pushes or manual workflow dispatch.
2. Checks out the source code.
3. Sets up Docker Buildx.
4. Authenticates with GitHub Container Registry.
5. Builds the Docker image.
6. Pushes the image to GHCR.

Docker image:

`ghcr.io/ganeshm2905/accuknox-qa-trainee-assessment:latest`

**Note:** Image building and publishing are automated. Kubernetes deployment to the Minikube cluster is currently performed manually.

## 4. Python Monitoring Scripts

### System Health Monitoring

File: `scripts/system_health_monitor.py`

Features:

- CPU usage monitoring.
- Memory usage monitoring.
- Disk usage monitoring.
- Warning alerts when resource usage exceeds 80%.

Run:

```bash
python3 scripts/system_health_monitor.py
```

### Application Health Checker

File: `scripts/application_health_checker.py`

Features:

- Checks application availability.
- Retrieves HTTP response status codes.
- Identifies healthy applications, redirects, and unreachable services.
- Uses a 10-second request timeout.

Run:

```bash
python3 scripts/application_health_checker.py
```

Enter a website URL when prompted.

## 5. HTTPS and TLS Configuration

HTTPS is configured using Kubernetes Ingress and a self-signed TLS certificate.

### Enable Ingress

```bash
minikube addons enable ingress
```

### Generate TLS Certificate

```bash
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
-keyout tls.key \
-out tls.crt \
-subj "/CN=wisecow.local/O=Wisecow" \
-addext "subjectAltName=DNS:wisecow.local"
```

### Create Kubernetes TLS Secret

```bash
kubectl create secret tls wisecow-tls \
--cert=tls.crt \
--key=tls.key
```

### Apply Ingress

```bash
kubectl apply -f kubernetes/ingress.yaml
```

### Verify Ingress

```bash
kubectl get ingress
```

### Test HTTPS

```bash
curl -k --resolve wisecow.local:443:192.168.49.2 https://wisecow.local
```

The `-k` option is used because the certificate is self-signed. This setup is intended for local assessment testing, not production certificate validation.

**Security:** TLS private keys and certificates are excluded through `.gitignore`. Never commit private keys to GitHub.

## 6. Testing Results

| Component | Result |
|---|---|
| Docker image build | Successful |
| Docker container execution | Successful |
| Wisecow HTTP response | Successful |
| Kubernetes Deployment | 2/2 replicas running |
| Kubernetes Service | Successful |
| Python System Health Monitor | Successful |
| Python Application Health Checker | HTTP 200 verified |
| GitHub Actions CI pipeline | Successful |
| Kubernetes Ingress | Successful |
| HTTPS/TLS test | Successful |

## 7. Repository

GitHub Repository:

https://github.com/GaneshM2905/accuknox-qa-trainee-assessment

---

## Author

**Ganesh Madhavamala**

GitHub: [GaneshM2905](https://github.com/GaneshM2905)