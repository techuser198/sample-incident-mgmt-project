# Incident Management Web Application

Production-grade Flask + Kubernetes + PostgreSQL project.

------------------------------------------------------------------------

## 🚀 Overview

This project demonstrates a production-style web application deployed
on:

-   PostgreSQL running inside WSL
-   Minikube running inside WSL (Docker driver)
-   Docker Desktop as container engine
-   Kubernetes Deployment + Service
-   Flask application served via Gunicorn

The application supports:

-   Create Incident
-   Edit Incident
-   Resolve Incident
-   Delete Incident
-   Status tracking (OPEN / RESOLVED)

------------------------------------------------------------------------

## 🏗 Architecture

Windows\
│\
├── Docker Desktop (Engine)\
│\
└── WSL (Ubuntu)\
├── PostgreSQL (devdb)\
├── Minikube (Docker driver)\
└── Flask App Pod (Gunicorn)

------------------------------------------------------------------------

## 🛠 Requirements

### 1. Windows 10/11

-   WSL2 installed
-   Ubuntu installed

Check:

    wsl --status

### 2. Docker Desktop

-   WSL integration enabled

Verify inside WSL:

    docker version

### 3. Minikube (inside WSL)

    minikube start --driver=docker

### 4. kubectl

    kubectl version --client

### 5. PostgreSQL (inside WSL)

    sudo apt install postgresql postgresql-contrib -y
    sudo service postgresql start

------------------------------------------------------------------------

## 🗄 Database Setup

Create user and DB:

    CREATE USER devuser WITH PASSWORD 'devpassword';
    CREATE DATABASE devdb OWNER devuser;
    GRANT ALL PRIVILEGES ON DATABASE devdb TO devuser;

Enable remote access:

postgresql.conf:

    listen_addresses = '*'

pg_hba.conf:

    host all all 0.0.0.0/0 md5

Restart:

    sudo service postgresql restart

Run schema:

    psql -U devuser -d devdb -f db/schema.sql

------------------------------------------------------------------------

## 📦 Build & Deploy

### Build inside Minikube

    eval $(minikube docker-env)
    docker build -t incident-mgmt-web:latest .

### Update Secret

Ensure k8s/secret.yaml contains:

    postgresql://devuser:devpassword@host.docker.internal:5432/devdb

### Deploy

    kubectl apply -f k8s/
    kubectl rollout restart deployment flask-app

### Access Application

    kubectl port-forward service/flask-service 9090:80

Open browser:

    http://localhost:9090

------------------------------------------------------------------------

## 🧪 Features

-   Full CRUD operations
-   Flash notifications
-   Status workflow
-   Production Gunicorn server
-   Kubernetes Deployment
-   Secret-based DB configuration

------------------------------------------------------------------------

## 🔍 Troubleshooting

Check pod:

    kubectl get pods

Check logs:

    kubectl logs <pod-name>

------------------------------------------------------------------------

## 📈 Future Enhancements

-   Authentication & RBAC
-   REST API integration
-   Horizontal Pod Autoscaler
-   Liveness & Readiness probes
-   CI/CD pipeline
-   Helm chart packaging

------------------------------------------------------------------------

This project demonstrates containerization, orchestration, networking,
and external database integration in a DevOps workflow.
