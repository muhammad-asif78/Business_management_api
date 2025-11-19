# app/services/roles/roles_service.py
class RoleService:

    # Define which role can access which modules
    ROLE_ACCESS = {
        "admin": ["admin", "user", "manager", "accounts", "hr"],
        "hr": ["hr"],
        "accounts": ["accounts"],
        "manager": ["manager"],
        "user": ["user"]
    }

    @staticmethod
    def get_accessible_modules(role: str) -> list[str]:
        """
        Get list of modules accessible to a role.
        
        Args:
            role: Role string (admin, hr, accounts, manager, user)
            
        Returns:
            List of module names accessible to the role
        """
        return RoleService.ROLE_ACCESS.get(role, [])
