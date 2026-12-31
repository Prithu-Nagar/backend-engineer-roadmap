# Deployment & Infrastructure

Cloud deployment guides, Infrastructure as Code (IaC) templates, and server configuration scripts for deploying Python backend architectures to production cloud providers (Render, AWS, Fly.io).

## Contents

- **`render.yaml`**: Infrastructure-as-Code blueprint configuration for deploying FastAPI web services and background workers on Render.
- **`nginx.conf`**: Reverse proxy configuration template with SSL/TLS termination, rate limiting, and security headers.
- **`systemd/`**: Production systemd service unit files for managing persistent background worker daemons.

---

## Deployment Standards

- **1-Worker Rule**: In-memory / SQLite production setups adhere strictly to single-worker concurrency to prevent race conditions.
- **Environment Isolation**: Absolute separation of configuration via environment variables (`.env`).
- **Zero-Downtime Reloads**: Rolling updates and graceful shutdown handling for persistent ASGI workers (`Uvicorn`).
