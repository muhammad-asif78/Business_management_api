# app/dependencies/roles.py
from fastapi import Depends, HTTPException
from app.dependencies.auth import get_current_user
from app.services.roles.roles_service import RoleService


def require_role(allowed_roles: list[str]):
    """
    Dependency factory for role-based access control.
    Admin users always bypass role checks and have access to all endpoints.
    
    Args:
        allowed_roles: List of role name strings that can access the endpoint (e.g., ["admin", "hr"])
        
    Returns:
        Dependency function that checks user role
    """
    def role_checker(current_user=Depends(get_current_user)):
        # Get role name from relationship
        if current_user.role:
            user_role_name = current_user.role.name.lower()
        else:
            # User has no role assigned
            raise HTTPException(
                status_code=403,
                detail="Access denied. User has no role assigned."
            )
        
        # Admin users have full access to all endpoints
        if user_role_name == "admin":
            return current_user
        
        # Check if user's role name is in allowed roles (case-insensitive)
        allowed_roles_lower = [r.lower() for r in allowed_roles]
        if user_role_name in allowed_roles_lower:
            return current_user
        
        # Access denied
        raise HTTPException(
            status_code=403,
            detail=f"Access denied. Allowed roles: {allowed_roles}. Your role: {user_role_name}"
        )
    return role_checker


def get_user_modules(current_user=Depends(get_current_user)):
    """
    Returns list of modules accessible to the current user's role.
    
    Returns:
        List of module names accessible to the user
    """
    # Get role name from relationship
    if current_user.role:
        role_name = current_user.role.name.lower()
    else:
        return []  # No role assigned, no modules accessible
    
    return RoleService.get_accessible_modules(role_name)
