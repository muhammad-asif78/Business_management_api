# app/services/user/user_services.py
from sqlalchemy.orm import Session
from app.models.user.user import User, UserRole
from app.schemas.user.user import UserCreate, UserUpdate
from app.core.security import hash_password


class UserService:

    @staticmethod
    def get_all_users(db: Session):
        """Get all users from database"""
        return db.query(User).all()

    @staticmethod
    def get_user_by_id(db: Session, user_id: int):
        """Get user by ID"""
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def get_user_by_email(db: Session, email: str):
        """Get user by email"""
        return db.query(User).filter(User.email == email).first()

    @staticmethod
    def create_user(db: Session, data: UserCreate) -> User:
        """
        Create a new user.
        Only admin can create users.
        
        Args:
            db: Database session
            data: UserCreate schema with user data
            
        Returns:
            Created User object
        """
        # Check if email already exists
        existing_user = db.query(User).filter(User.email == data.email).first()
        if existing_user:
            raise ValueError(f"User with email {data.email} already exists")
        
        # Generate name from email if not provided
        name = data.name
        if not name:
            name = data.email.split("@")[0]
        
        new_user = User(
            name=name,
            email=data.email,
            hashed_password=hash_password(data.password),
            role=data.role
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user

    @staticmethod
    def update_user(db: Session, user_id: int, data: UserUpdate) -> User:
        """
        Update user information.
        Only admin can update users.
        
        Args:
            db: Database session
            user_id: ID of user to update
            data: UserUpdate schema with fields to update
            
        Returns:
            Updated User object or None if user not found
        """
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return None

        if data.name is not None:
            user.name = data.name
        if data.email is not None:
            # Check if email is already taken by another user
            existing = db.query(User).filter(User.email == data.email, User.id != user_id).first()
            if existing:
                raise ValueError(f"Email {data.email} is already taken")
            user.email = data.email
        if data.role is not None:
            user.role = data.role
        if data.password is not None:
            user.hashed_password = hash_password(data.password)

        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def delete_user(db: Session, user_id: int) -> bool:
        """
        Delete a user by ID.
        Only admin can delete users.
        
        Args:
            db: Database session
            user_id: ID of user to delete
            
        Returns:
            True if deleted, False if user not found
        """
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return False

        db.delete(user)
        db.commit()
        return True

    @staticmethod
    def assign_role(db: Session, user_id: int, role: UserRole) -> User:
        """
        Assign a role to a user.
        Only admin can assign roles.
        Valid roles: hr, manager, accounts (admin cannot be assigned via this endpoint)
        
        Args:
            db: Database session
            user_id: ID of user to assign role to
            role: UserRole enum value
            
        Returns:
            Updated User object or None if user not found
        """
        # Prevent assigning admin role via this endpoint (security)
        if role == UserRole.admin:
            raise ValueError("Cannot assign admin role via this endpoint")
        
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return None
        
        user.role = role
        db.commit()
        db.refresh(user)
        return user
