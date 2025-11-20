from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Import HR sub-routers
from app.api.v1.hr.hr_employee_router import router as hr_employee_router
from app.api.v1.hr.documents_router import router as documents_router
from app.api.v1.hr.performance_router import router as performance_router
from app.api.v1.hr.policies_router import router as policies_router

# Import Manager routers
from app.api.v1.manager.attendance import router as manager_attendance_router
from app.api.v1.manager.orders_router import router as manager_orders_router
from app.api.v1.manager.sales_router import router as manager_sales_router

# Import Accounts routers
from app.api.v1.accounts.purchases_router import router as accounts_purchases_router
from app.api.v1.accounts.sales_router import router as accounts_sales_router
from app.api.v1.accounts.expenses_router import router as accounts_expenses_router

# Import User router
from app.api.v1.user.user_router import router as user_router

# Import Roles router
from app.api.v1.roles.roles_router import router as roles_router

# Import Roles Initialization router
from app.api.v1.roles_init import router as roles_init_router

# Import Auth router
from app.api.v1.auth import router as auth_router

# Auth dependencies
from app.dependencies.auth import get_current_user
from app.dependencies.roles import require_role

# Database
from app.core.database import Base, engine

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI(
    title="Business Chain API",
    description="API for HR, User, Accounts, and Manager modules with role-based auth",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# -------------------- Include Routers --------------------
# 1️⃣ Authentication routes (register, login, me)
app.include_router(auth_router, prefix="/api/v1/auth", tags=["Authentication"])

# 2️⃣ Users routes (admin only)
app.include_router(user_router, prefix="/api/v1/user", tags=["Users"])

# 2️⃣ Roles routes (admin only)
app.include_router(roles_router, prefix="/api/v1/roles", tags=["Roles"])

# 2️⃣ Roles Initialization (public - for seeding roles)
app.include_router(roles_init_router, prefix="/api/v1", tags=["Roles Initialization"])

# 3️⃣ HR sub-routers
app.include_router(hr_employee_router, prefix="/api/v1/hr/employees", tags=["HR Employees"])
app.include_router(documents_router, prefix="/api/v1", tags=["HR Documents"])
app.include_router(performance_router, prefix="/api/v1", tags=["HR Performance"])
app.include_router(policies_router, prefix="/api/v1", tags=["HR Policies"])

# 4️⃣ Manager routers
app.include_router(manager_attendance_router, prefix="/api/v1/manager/attendance", tags=["Manager Attendance"])
app.include_router(manager_orders_router, prefix="/api/v1/manager/orders", tags=["Manager Orders"])
app.include_router(manager_sales_router, prefix="/api/v1/manager/sales", tags=["Manager Sales"])

# 5️⃣ Accounts routers
app.include_router(accounts_purchases_router, prefix="/api/v1/accounts/purchases", tags=["Accounts Purchases"])
app.include_router(accounts_sales_router, prefix="/api/v1/accounts/sales", tags=["Accounts Sales"])
app.include_router(accounts_expenses_router, prefix="/api/v1/accounts/expenses", tags=["Accounts Expenses"])

# -------------------- General Endpoints --------------------
@app.get("/")
def root():
    return {"message": "Business Chain API is running!"}

@app.get("/profile")
def profile(current_user=Depends(get_current_user)):
    """
    Returns current logged-in user's info
    Works for all roles: admin, HR, Manager, Accounts, User
    """
    return {
        "message": f"Hello {current_user.email}",
        "id": current_user.id,
        "name": current_user.name,
        "role": current_user.role.name if current_user.role else None
    }

# -------------------- Role-based example endpoints --------------------
@app.get("/hr-area")
def hr_area(current_user=Depends(require_role(["admin", "hr"]))):
    return {"message": f"HR Access Granted: {current_user.email}"}

@app.get("/manager-area")
def manager_area(current_user=Depends(require_role(["admin", "manager"]))):
    return {"message": f"Manager Access Granted: {current_user.email}"}

@app.get("/accounts-area")
def accounts_area(current_user=Depends(require_role(["admin", "accounts"]))):
    return {"message": f"Accounts Access Granted: {current_user.email}"}

@app.get("/admin-area")
def admin_area(current_user=Depends(require_role(["admin"]))):
    return {"message": f"Admin Access Granted: {current_user.email}"}
