# app/services/roles/roles_service.py
from sqlalchemy.orm import Session
from app.models.roles.role import Role
from app.schemas.roles.role import RoleCreate
from typing import List


class RoleService:

    # Define which role can access which modules (by role name)
    ROLE_ACCESS = {
        "admin": ["admin", "user", "manager", "accounts", "hr"],
        "hr": ["hr"],
        "accounts": ["accounts"],
        "manager": ["manager"],
        "user": ["user"]
    }

    @staticmethod
    def get_accessible_modules(role_name: str) -> list[str]:
        """
        Get list of modules accessible to a role by name.
        
        Args:
            role_name: Role name string (admin, hr, accounts, manager, user)
            
        Returns:
            List of module names accessible to the role
        """
        return RoleService.ROLE_ACCESS.get(role_name.lower(), [])

    @staticmethod
    def create_role(db: Session, role_data: RoleCreate) -> Role:
        """
        Create a new role.
        
        Args:
            db: Database session
            role_data: RoleCreate schema with role data
            
        Returns:
            Created Role object
        """
        # Check if role with same name already exists
        existing_role = db.query(Role).filter(Role.name == role_data.name).first()
        if existing_role:
            raise ValueError(f"Role with name '{role_data.name}' already exists")
        
        role = Role(**role_data.model_dump())
        db.add(role)
        db.commit()
        db.refresh(role)
        return role

    @staticmethod
    def get_all_roles(db: Session) -> List[Role]:
        """
        Get all roles from database.
        
        Args:
            db: Database session
            
        Returns:
            List of all Role objects
        """
        return db.query(Role).all()

    @staticmethod
    def get_role_by_id(db: Session, role_id: int) -> Role | None:
        """
        Get role by ID.
        
        Args:
            db: Database session
            role_id: Role ID
            
        Returns:
            Role object or None if not found
        """
        return db.query(Role).filter(Role.id == role_id).first()

    @staticmethod
    def get_role_by_name(db: Session, role_name: str) -> Role | None:
        """
        Get role by name.
        
        Args:
            db: Database session
            role_name: Role name
            
        Returns:
            Role object or None if not found
        """
        return db.query(Role).filter(Role.name == role_name).first()
