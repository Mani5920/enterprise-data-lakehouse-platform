# Enterprise Data Lakehouse Platform

    A multinational enterprise lakehouse ingesting ERP, CRM, HR, Finance, IoT and API data into Bronze, Silver and Gold layers.

    ## What this repository contains

    - Runnable local development environment for VS Code
    - Synthetic data generators
    - Python/SQL transformation code
    - Docker Compose services
    - Automated tests
    - GitHub Actions CI workflow
    - Architecture and operational documentation
    - Sample configuration with no real credentials

    ## Quick start

    1. Install Docker Desktop, Git and VS Code.
    2. Open this folder in VS Code.
    3. Copy `.env.example` to `.env`.
    4. Run:

       ```bash
       docker compose up --build -d
       ```

    5. Create sample data:

       ```bash
       python -m src.generate_data
       ```

    6. Run the pipeline:

       ```bash
       python -m src.pipeline
       ```

    7. Run tests:

       ```bash
       pytest -q
       ```

    ## Services

    - PostgreSQL for source simulation
- Python pipeline container
- Optional Airflow-compatible DAG folder

    ## Important

    This is a portfolio-grade local reference implementation using synthetic data.
    Cloud-specific folders show how the same design maps to Azure, Databricks,
    Airflow, Kafka, dbt, Great Expectations and Power BI. Never commit `.env`,
    secrets, access keys or real customer data.
