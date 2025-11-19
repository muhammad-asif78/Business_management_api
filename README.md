# Business Chain API

A FastAPI-based REST API with role-based authentication for HR, Manager, and Accounts modules.

## 🚀 Quick Start Guide

### Prerequisites

- Python 3.10 or higher
- PostgreSQL database
- `uv` package manager (or use `pip`)

### Step 1: Install Dependencies

#### Option A: Using `uv` (Recommended)
```bash
# Install uv if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv sync
```

#### Option B: Using `pip`
```bash
pip install -e .
# Or install from requirements
pip install fastapi uvicorn sqlalchemy psycopg2-binary alembic python-jose[cryptography] passlib[bcrypt] python-dotenv pydantic[email] bcrypt
```

### Step 2: Set Up Environment Variables

Create a `.env` file in the project root:

```bash
# Database Configuration
DATABASE_URL=postgresql://username:password@localhost:5432/business_chain_db

# JWT Configuration
SECRET_KEY=your-secret-key-here-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_SECONDS=86400
```

**Example `.env` file:**
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/business_chain_db
SECRET_KEY=09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_SECONDS=86400
```

### Step 3: Set Up PostgreSQL Database

```bash
# Create database
createdb business_chain_db

# Or using psql
psql -U postgres
CREATE DATABASE business_chain_db;
\q
```

### Step 4: Run Database Migrations

```bash
# Initialize Alembic (if not already done)
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

**Note:** The app will also create tables automatically on startup if they don't exist (see `main.py`).

### Step 5: Run the Application

#### Option A: Using `uvicorn` directly
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Option B: Using `uv run`
```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Option C: Using Python directly
```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: **http://localhost:8000**

### Step 6: Access API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📝 API Usage

### 1. Register a User

```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "hr@example.com",
    "password": "password123",
    "role": "hr"
  }'
```

**Available roles:** `hr`, `manager`, `accounts`, `user`, `admin`

### 2. Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "hr@example.com",
    "password": "password123"
  }'
```

Response will include an `access_token`. Save this token for authenticated requests.

### 3. Access Protected Endpoints

```bash
# Example: Get HR employees (requires HR role)
curl -X GET "http://localhost:8000/api/v1/hr/employees" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## 🎯 Available Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login and get access token
- `GET /auth/me` - Get current user info

### HR Endpoints (requires `hr` role)
- `GET /api/v1/hr/employees` - List all employees
- `POST /api/v1/hr/employees` - Create employee
- `GET /api/v1/hr/employees/{id}` - Get employee by ID
- `PUT /api/v1/hr/employees/{id}` - Update employee
- `DELETE /api/v1/hr/employees/{id}` - Delete employee
- `GET /api/v1/hr/documents` - List documents
- `POST /api/v1/hr/documents` - Create document
- `GET /api/v1/hr/performance` - List performance records
- `POST /api/v1/hr/performance` - Create performance record
- `GET /api/v1/hr/policies` - List policies
- `POST /api/v1/hr/policies` - Create policy

### Manager Endpoints (requires `manager` role)
- `GET /api/v1/manager/attendance` - List attendance records
- `POST /api/v1/manager/attendance` - Create attendance record
- `GET /api/v1/manager/orders` - List orders
- `POST /api/v1/manager/orders` - Create order
- `GET /api/v1/manager/sales` - List sales
- `POST /api/v1/manager/sales` - Create sale

### Accounts Endpoints (requires `accounts` role)
- `GET /api/v1/accounts/purchases` - List purchases
- `POST /api/v1/accounts/purchases` - Create purchase
- `GET /api/v1/accounts/sales` - List sales
- `POST /api/v1/accounts/sales` - Create sale
- `GET /api/v1/accounts/expenses` - List expenses
- `POST /api/v1/accounts/expenses` - Create expense

## 🔐 Role-Based Access

Each endpoint is protected by role-based authentication:
- **HR** users can only access HR endpoints
- **Manager** users can only access Manager endpoints
- **Accounts** users can only access Accounts endpoints
- **Admin** users can access all endpoints

## 🛠️ Development

### Run Tests (if available)
```bash
pytest
```

### Create New Migration
```bash
alembic revision --autogenerate -m "Description of changes"
alembic upgrade head
```

### Check Database Status
```bash
alembic current
alembic history
```

## 📦 Project Structure

```
Business_chain_api/
├── app/
│   ├── api/v1/          # API routes
│   ├── core/            # Core configuration (database, security)
│   ├── dependencies/    # Auth and role dependencies
│   ├── models/          # SQLAlchemy models
│   ├── schemas/         # Pydantic schemas
│   ├── services/        # Business logic
│   └── main.py          # FastAPI app entry point
├── alembic/             # Database migrations
├── alembic.ini          # Alembic configuration
├── pyproject.toml       # Project dependencies
└── .env                 # Environment variables (create this)
```

## 🐛 Troubleshooting

### Database Connection Error
- Check PostgreSQL is running: `pg_isready`
- Verify `DATABASE_URL` in `.env` is correct
- Ensure database exists: `psql -l | grep business_chain_db`

### Import Errors
- Make sure you're in the project root directory
- Activate virtual environment if using one
- Run `pip install -e .` to install in editable mode

### Migration Issues
- Check `alembic.ini` configuration
- Ensure all models are imported in `alembic/env.py`
- Try: `alembic upgrade head --sql` to see SQL without executing

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Alembic Documentation](https://alembic.sqlalchemy.org/)

