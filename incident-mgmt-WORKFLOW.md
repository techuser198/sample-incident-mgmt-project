# Internal Workflow & Architecture Diagram

## 🔁 High-Level Request Flow

User (Browser) │ ▼ WSL localhost (Port Forward) │ ▼ Kubernetes Service
(NodePort / ClusterIP) │ ▼ Flask Pod (Gunicorn) │ ▼ SQLAlchemy ORM │ ▼
PostgreSQL (WSL)

------------------------------------------------------------------------

## 🧠 Detailed Component Flow

1.  User sends HTTP request from browser.
2.  kubectl port-forward maps local port to Kubernetes Service.
3.  Service forwards traffic to Flask Pod.
4.  Gunicorn handles request.
5.  Flask route processes request.
6.  SQLAlchemy queries PostgreSQL.
7.  PostgreSQL returns data.
8.  Flask renders template.
9.  HTML response returned to browser.

------------------------------------------------------------------------

## 🏗 Container-Level Architecture

+---------------------------+
| ## Windows Host           |
|                           |
| Docker Desktop Engine     |
+---------------------------+

              |
              ▼

+---------------------------+
| ## WSL Ubuntu             |
|                           |
| PostgreSQL (devdb)        |
| Minikube Cluster └──      |
| Flask Pod                 |
+---------------------------+

------------------------------------------------------------------------

## 🔄 CRUD Operation Flow

CREATE Browser → Flask → DB INSERT → Commit → Redirect

EDIT Browser → Flask → DB UPDATE → Commit → Redirect

RESOLVE Browser → Flask → Update status → Commit → Redirect

DELETE Browser → Flask → DB DELETE → Commit → Redirect

------------------------------------------------------------------------

## 🔐 Secret Handling Flow

Kubernetes Secret │ ▼ Environment Variable (DATABASE_URL) │ ▼ Flask
Config │ ▼ SQLAlchemy Engine

------------------------------------------------------------------------

## 📊 Deployment Flow

Developer → Docker Build → Minikube Docker Env\
→ Kubernetes Deployment\
→ Pod Running\
→ Service Exposed\
→ Port Forward\
→ Browser Access

------------------------------------------------------------------------

This workflow represents a production-style DevOps pipeline operating
fully within a WSL + Minikube environment.
