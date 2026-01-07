# Healthcare Analytics & Monitoring System

A production-grade local data engineering project.

## Architecture
- **Ingestion**: Python Scripts (Kaggle API)
- **Orchestration**: Apache Airflow
- **Processing**: Apache Spark
- **Warehouse**: PostgreSQL
- **Visualization**: Streamlit / Power BI

## Setup
1. Install Docker Desktop and ensure it is running.
2. Create a `.env` file with `AIRFLOW_UID=50000` (optional, for Linux/Mac compatibility, usually fine on Windows Docker).
3. Run `docker-compose up airflow-init` to initialize the database.
4. Run `docker-compose up -d` to start services.
5. Create a virtual environment and install requirements: `pip install -r requirements.txt`.

## Services
- Airflow: http://localhost:8080 (admin/admin)
- Spark Master: http://localhost:9090
