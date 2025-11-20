# Business Chain API

A comprehensive FastAPI-based REST API for managing business operations with role-based access control (RBAC). This API supports multiple modules including HR management, Manager operations, Accounts, and User management.

## 🚀 Features

- **Role-Based Access Control (RBAC)**: Database-driven role system with dynamic role assignment
- **JWT Authentication**: Secure token-based authentication
- **Multiple Modules**:
  - **HR Module**: Employee management, performance tracking, policies, documents
  - **Manager Module**: Attendance, orders, sales management
  - **Accounts Module**: Purchases, sales, expenses tracking
  - **User Management**: Complete user CRUD operations
- **Dynamic Role System**: Roles stored in database, can be created and assigned dynamically
- **RESTful API**: Clean, well-documented API endpoints
- **PostgreSQL Database**: Robust relational database with SQLAlchemy ORM
- **Alembic Migrations**: Database version control and migrations
- **OpenAPI Documentation**: Auto-generated Swagger UI documentation

## 📋 Prerequisites

- Python 3.10+
- PostgreSQL 12+
- pip or uv (package manager)

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd Business_chain_api
```

### 2. Create Virtual Environment

```bash
# Using venv
python3 -m venv .venv

# Activate virtual environment
# On Linux/Mac:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
# Using pip
pip install -r requirements.txt

# Or using uv (if available)
uv pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the root directory:

```env
# Database Configuration
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/Business_chain_api

# JWT Configuration
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_SECONDS=86400

# Supabase Configuration (Optional - for file storage)
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-supabase-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-supabase-service-role-key
SUPABASE_BUCKET_NAME=user-pdfs
SUPABASE_BUCKET_URL=https://your-project.storage.supabase.co/storage/v1/s3
SUPABASE_REGION=ap-southeast-1
```

### 5. Database Setup

#### Create Database

```bash
# Connect to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE Business_chain_api;
\q
```

#### Run Migrations

```bash
# Initialize Alembic (if not already done)
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

#### Initialize Roles

After setting up the database, initialize default roles:

**Option 1: Using API Endpoint**
```bash
curl -X POST "http://127.0.0.1:8000/api/v1/roles-init/"
```

**Option 2: Using Python Script**
```python
# Create a script or use Python shell
from app.core.database import SessionLocal
from app.models.roles.role import Role

db = SessionLocal()
roles = [
    {"name": "admin", "description": "Administrator with full access"},
    {"name": "hr", "description": "Human Resources role"},
    {"name": "manager", "description": "Manager role"},
    {"name": "accounts", "description": "Accounts role"},
    {"name": "user", "description": "Regular user role"}
]

for role_data in roles:
    if not db.query(Role).filter(Role.name == role_data["name"]).first():
        role = Role(**role_data)
        db.add(role)

db.commit()
db.close()
```

## 🏃 Running the Application

### Development Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **API**: http://127.0.0.1:8000
- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

### Production Server

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## 📚 API Documentation

### Authentication Endpoints

#### Register User
```http
POST /api/v1/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123",
  "name": "John Doe",
  "role_id": 1
}
```

#### Login
```http
POST /api/v1/auth/token
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

#### Get Current User
```http
GET /api/v1/auth/me
Authorization: Bearer <token>
```

#### Get Available Roles (for dropdowns)
```http
GET /api/v1/auth/roles-options
```

### User Management Endpoints (Admin Only)

All endpoints require `Authorization: Bearer <admin_token>`

- `GET /api/v1/user/` - Get all users
- `POST /api/v1/user/create` - Create new user
- `GET /api/v1/user/{user_id}` - Get user by ID
- `PUT /api/v1/user/{user_id}` - Update user
- `PUT /api/v1/user/{user_id}/assign-role/{role_id}` - Assign role to user
- `DELETE /api/v1/user/{user_id}` - Delete user

### Role Management Endpoints (Admin Only)

- `GET /api/v1/roles/` - Get all roles
- `POST /api/v1/roles/` - Create new role
- `GET /api/v1/roles/{role_id}` - Get role by ID
- `GET /api/v1/roles/options` - Get roles for dropdowns (public)

### HR Module Endpoints

Requires `hr` or `admin` role:

- `GET /api/v1/hr/employees/` - Get all employees
- `POST /api/v1/hr/employees/` - Create employee
- `GET /api/v1/hr/employees/{id}` - Get employee by ID
- `PUT /api/v1/hr/employees/{id}` - Update employee
- `DELETE /api/v1/hr/employees/{id}` - Delete employee

Similar endpoints for:
- `/api/v1/hr/documents/`
- `/api/v1/hr/performance/`
- `/api/v1/hr/policies/`

### Manager Module Endpoints

Requires `manager` or `admin` role:

- `/api/v1/manager/attendance/`
- `/api/v1/manager/orders/`
- `/api/v1/manager/sales/`

### Accounts Module Endpoints

Requires `accounts` or `admin` role:

- `/api/v1/accounts/purchases/`
- `/api/v1/accounts/sales/`
- `/api/v1/accounts/expenses/`

## 🔐 Role-Based Access Control

### Available Roles

1. **admin**: Full access to all modules and endpoints
2. **hr**: Access to HR module only
3. **manager**: Access to Manager module only
4. **accounts**: Access to Accounts module only
5. **user**: Limited access (can be customized)

### Role Permissions

- **Admin**: Can access all endpoints, create users, assign roles, manage all modules
- **HR**: Can only access HR-related endpoints (`/api/v1/hr/*`)
- **Manager**: Can only access Manager-related endpoints (`/api/v1/manager/*`)
- **Accounts**: Can only access Accounts-related endpoints (`/api/v1/accounts/*`)

### Using Roles in API Calls

```bash
# Get admin token
TOKEN=$(curl -X POST "http://127.0.0.1:8000/api/v1/auth/token" \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@example.com", "password": "admin123"}' \
  | jq -r '.access_token')

# Use token in requests
curl -X GET "http://127.0.0.1:8000/api/v1/user/" \
  -H "Authorization: Bearer $TOKEN"
```

## 📁 Project Structure

```
Business_chain_api/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── auth.py              # Authentication endpoints
│   │       ├── roles_init.py        # Role initialization
│   │       ├── user/
│   │       │   └── user_router.py   # User management
│   │       ├── roles/
│   │       │   └── roles_router.py  # Role management
│   │       ├── hr/                  # HR module endpoints
│   │       ├── manager/             # Manager module endpoints
│   │       └── accounts/            # Accounts module endpoints
│   ├── core/
│   │   ├── config.py                # Configuration
│   │   ├── database.py              # Database connection
│   │   └── security.py              # JWT & password hashing
│   ├── dependencies/
│   │   ├── auth.py                  # Authentication dependency
│   │   └── roles.py                 # Role-based access control
│   ├── models/
│   │   ├── user/
│   │   │   └── user.py              # User model
│   │   ├── roles/
│   │   │   └── role.py              # Role model
│   │   ├── hr/                      # HR models
│   │   ├── manager/                 # Manager models
│   │   └── accounts/                # Accounts models
│   ├── schemas/
│   │   ├── user/                    # User schemas
│   │   ├── roles/                   # Role schemas
│   │   └── ...                      # Other schemas
│   ├── services/
│   │   ├── user/                    # User services
│   │   ├── roles/                   # Role services
│   │   └── ...                      # Other services
│   └── main.py                      # FastAPI application
├── alembic/                          # Database migrations
├── .env                              # Environment variables
├── pyproject.toml                    # Project dependencies
└── README.md                         # This file
```

## 🧪 Testing

### Test Registration

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "test123",
    "name": "Test User",
    "role_id": 1
  }'
```

### Test Login

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/auth/token" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "test123"
  }'
```

### Test Protected Endpoint

```bash
TOKEN="your-token-here"
curl -X GET "http://127.0.0.1:8000/api/v1/user/" \
  -H "Authorization: Bearer $TOKEN"
```

## 🛠️ Technologies Used

- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM
- **PostgreSQL**: Relational database
- **Alembic**: Database migration tool
- **Pydantic**: Data validation using Python type annotations
- **JWT**: JSON Web Tokens for authentication
- **bcrypt**: Password hashing
- **Python-JOSE**: JWT encoding/decoding

## 📝 Database Migrations

### Create a New Migration

```bash
alembic revision --autogenerate -m "Description of changes"
```

### Apply Migrations

```bash
alembic upgrade head
```

### Rollback Migration

```bash
alembic downgrade -1
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `DATABASE_URL` | PostgreSQL connection string | Yes |
| `SECRET_KEY` | JWT secret key | Yes |
| `ALGORITHM` | JWT algorithm (default: HS256) | No |
| `ACCESS_TOKEN_EXPIRE_SECONDS` | Token expiration time (default: 86400) | No |
| `SUPABASE_URL` | Supabase project URL | No |
| `SUPABASE_KEY` | Supabase anon key | No |

## 🚨 Troubleshooting

### Database Connection Error

- Check PostgreSQL is running: `sudo systemctl status postgresql`
- Verify DATABASE_URL in `.env` file
- Ensure database exists: `psql -U postgres -l`

### Migration Errors

- Check Alembic version: `alembic current`
- Review migration files in `alembic/versions/`
- Manually fix database if needed

### Role Not Found Error

- Initialize roles: `POST /api/v1/roles-init/`
- Check roles table: `SELECT * FROM roles;`

### Authentication Errors

- Verify SECRET_KEY is set in `.env`
- Check token expiration time
- Ensure password is hashed correctly

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📞 Support

For support, email your-email@example.com or open an issue in the repository.

## 🙏 Acknowledgments

- FastAPI community
- SQLAlchemy documentation
- All contributors

---

**Made with ❤️ using FastAPI**

