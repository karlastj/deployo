Store & Product API (FastAPI)

A FastAPI application featuring CRUD and list endpoints for "store" and "product" resources (a one-to-many relationship: one store has multiple products; a product belongs to exactly one store and cannot exist without it).
Structure

    db_models.py — SQLAlchemy ORM models (Store, Product)
    pydantic_models.py — Pydantic models for input (Create/Update) and output (response_model)
    database.py — Database configuration and session dependency
    main.py — FastAPI application containing the endpoints
    Dockerfile — Docker image for the application (exposes port 9206)
    docker-compose.yml — Service definition used for deployment on the production (PROD) server (see the CI/CD section)
    deploy/ — Ansible playbook (playbook.yml), inventory (inventory.yml) for deployment to production
    .github/workflows/deploy-prod.yml — CI/CD pipeline: builds and pushes the Docker image, followed by an Ansible deployment to production
    requirements.txt — Python dependencies (versions are not pinned)
