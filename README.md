## Project Structure

```
.
├──── code                         # FastAPi app source code
|      ├── alembic/                # Database migrations
|      ├── app/                    # Application code
|      │   ├── api/                # API routes
|      │   │   └── v1/             # API version 1
|      │   │       ├── endpoints/  # API endpoints
|      │   │       └── api.py      # API router
|      │   ├── core/               # Core configuration
|      │   ├── db/                 # Database models and session
|      │   ├── dependencies/       # Dependency injection
|      │   ├── exceptions/         # Custom exceptions
|      │   ├── middlewares/        # Middleware functions
|      │   ├── models/             # SQLAlchemy models
|      │   ├── repositories/       # Data access layer
|      │   ├── schemas/            # Pydantic schemas
|      │   ├── services/           # Business logic
|      │   ├── utils/              # Utility functions
|      │   └── main.py             # FastAPI application
|      ├── modules/                # Modules of fast api application (inherit parent(app) structure (not nested))
|      ├── docs/                   # Documentation
|      ├── tests/                  # Tests
|      │   ├── integration/        # Integration tests
|      │   └── unit/               # Unit tests
|      ├── .env.example            # Example environment variables
|      ├── .gitignore              # Git ignore file
|      ├── Dockerfile              # Docker configuration
|      ├── main.py                 # Application entry point
|      ├── pytest.ini              # Pytest configuration
|      ├── README.md               # Project documentation
|      ├── requirements.txt        # Python dependencies
|      └── setup.py                # Package setup
|
└── deployment                     # deployment 
               |── docker/         # Docker compose orchestrator
               └── k8s/            # Kubernetes orchestrator

```

## Getting Started

### Prerequisites

- Python 3.11
- PostgreSQL
- Docker (optional)

### Installation

#### Local Development
1. Go to code directory

```bash
cd code
```

2. Create and activate a virtual environment:

```bash
python3 -m venv ../venv
source ../venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

5. Up dependencies like databse
```bash
make up-dependency
```

6. Start the application:

```bash
python main.py
```



#### Docker Development

1. Create a `.env` file based on `.env.example`:

```bash
cp code/.env.example deployment/docker/.env
```

3. Start the containers:

```bash
make up
```

4. Remove the containers:

```bash
make down
```

5. Remove the containers with volumes:

```bash
make down-v
```

### Access the API

The API will be available at [http://localhost:8000](http://localhost:8000).

API documentation is available at:

- Swagger UI: [http://localhost:8000/api/v1/docs](http://localhost:8000/api/v1/docs)
- ReDoc: [http://localhost:8000/api/v1/redoc](http://localhost:8000/api/v1/redoc)

### Database Migrations

```bash
# Initialize migrations (first time only)
python3 -m alembic init alembic

# Create a new migration
python3 -m alembic revision --autogenerate -m "Migration message"

# Run migrations
python3 -m alembic upgrade head
```

# Generate SQL Script from migration/revision name

```bash
#  For the first migration— When it has no parent (Revises: is empty).
python3 -m alembic upgrade base:<revision_name> --sql > migration_script.sql
```

```bash
# If you want to generate a script that can be used to downgrade from the current revision to the base revision, you can use:
python3 -m alembic downgrade base --sql > migration_script.sql
```

```bash
# For the subsequent migration— When it has a parent (Revises: <revision_name>).
# This will generate a script that can be used to upgrade from the previous revision to the current one.
python3 -m alembic upgrade <from_rev>:<to_rev> --sql > migration_script.sql
```

```bash
# If you want the SQL to downgrade from to_rev back to from_rev, just reverse the order:
python3 -m alembic downgrade <to_rev>:<from_rev> --sql > migration_script.sql
```

```bash
# To list all revisions and order:
python3 -m alembic history --verbose
```

```bash
# To show the current revision:
python3 -m alembic current
```

```bash
# To inspect details of a specific revision:
python3 -m alembic show <revision_name>
```

---

### Environment Variables

Key environment variables for configuration:

- `API_V1_STR`: API version prefix
- `SECRET_KEY`: Secret key for JWT tokens
- `POSTGRES_SERVER`: PostgreSQL server address
- `POSTGRES_USER`: PostgreSQL username
- `POSTGRES_PASSWORD`: PostgreSQL password
- `POSTGRES_DB`: PostgreSQL database name
