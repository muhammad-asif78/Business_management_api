# app/dependencies/roles.py
from fastapi import Depends, HTTPException
from app.dependencies.auth import get_current_user
from app.services.roles.roles_service import RoleService


def require_role(allowed_roles: list[str]):
    """
    Dependency factory for role-based access control.
    Admin users always bypass role checks and have access to all endpoints.
    
    Args:
        allowed_roles: List of role strings that can access the endpoint
        
    Returns:
        Dependency function that checks user role
    """
    def role_checker(current_user=Depends(get_current_user)):
        # Convert enum to string value for comparison
        user_role = current_user.role.value if hasattr(current_user.role, 'value') else str(current_user.role)
        
        # Admin users have full access to all endpoints
        if user_role == "admin":
            return current_user
        
        # Check if user's role is in allowed roles
        if user_role in allowed_roles:
            return current_user
        
        # Access denied
        raise HTTPException(
            status_code=403,
            detail=f"Access denied. Allowed roles: {allowed_roles}. Your role: {user_role}"
        )
    return role_checker


def get_user_modules(current_user=Depends(get_current_user)):
    """
    Returns list of modules accessible to the current user's role.
    
    Returns:
        List of module names accessible to the user
    """
    # Convert enum to string value for lookup
    user_role = current_user.role.value if hasattr(current_user.role, 'value') else str(current_user.role)
    return RoleService.get_accessible_modules(user_role)
