# Farm Management System

Backend API using FastAPI + MySQL.


### Project Structure 

| Layer            | Role                                                    |
| ---------------- | ------------------------------------------------------- |
| **API**          | FastAPI routers: defines endpoints, depends on services |
| **Schemas**      | Input/output validators models with Pydantic            |
| **Services**     | Business logic and workflows (Use cases)                |
| **Repositories** | DB interaction via SQLAlchemy                           |
| **Models**       | SQLAlchemy ORM models                                   |
| **Core**         | Security, exceptions, app constants                     |
| **DB**           | Session creation, DB initialization, migrations         |
| **Utils**        | Reusable utility functions                              |


project_name/
│
├── app/
│   ├── __init__.py
│   ├── main.py                  # FastAPI app entry point
│   ├── config.py                # Configuration loader (env, DB, etc.)
│   │
│   ├── api/                     # Presentation Layer (FASTAPI routes)
│   │   ├── __init__.py
│   │   ├── deps.py              # Dependencies
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── users/user_routes.py
│   │
│   ├── core/                    # Application logic, constants
│   │   ├── __init__.py
│   │   ├── security.py          # Auth, JWT
│   │   └── exceptions.py
│   │
│   ├── models/                  # ORM Models (Infrastructure Layer)
│   │   ├── __init__.py
│   │   ├── users/users_model.py
│   │
│   ├── schemas/                 # Validator Schemas (DTOs)
│   │   ├── __init__.py
│   │   ├── users/users_schema.py
│   │
│   ├── services/                # Business logic (Use Cases)
│   │   ├── __init__.py
│   │   ├── users/users_service.py
│   │
│   ├── repositories/           # Database access layer
│   │   ├── __init__.py
│   │   ├── users/users_repo.py
│   │
│   ├── db/                      # DB Session and Init
│   │   ├── __init__.py
│   │   ├── base.py              # BaseModel from SQLAlchemy
│   │   ├── session.py           # DBSession dependency
│   │   └── init_db.py           # Initialize tables
│   │
│   └── utils/                   # Helper utilities
│       ├── __init__.py
│       └── helpers.py
│
├── tests/                       # TODO: Unit and integration tests
│   ├── __init__.py
│   ├── test_user.py
│   └── ...
│
├── .env                         # Environment variables
├── alembic/                     # DB migrations
├── alembic.ini
├── requirements.txt             # Libraries
├── Dockerfile
└── README.md
├── docker-compose.yml           # TODO
├── seeders/seed.py (defaults)
└── docker-entrypoint.sh         # TODO


# Resources
## Install dependencies
pip install -r requirements.txt
## Migrations 
https://alembic.sqlalchemy.org/en/latest/autogenerate.html
###  Run the migrations
alembic upgrade head
### See latest revision
alembic heads
### View history
alembic history
### Example: auto create a user table migration
alembic revision --autogenerate -m "create user table"


## Run seeder
python -m seeders

## Run app locally
uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload

## validator docs
https://docs.pydantic.dev/latest/

## SAMPLE REQUEST
POST http://localhost:8080/api/v1/users/create-user
{
  "username": "jane",
  "email": "jane@example.com",
  "password": "securepassword",
  "name": "Jane Doe",
  "role": "Manager"
}

# farm_management
