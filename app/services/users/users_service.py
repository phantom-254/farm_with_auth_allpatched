from sqlalchemy.orm import Session
from typing import List, Optional,Literal

from app.schemas.users.users_schema import (
    UserCreate,
    UserUpdate,
    UserResponse
)
from app.models.users.user_model import User
from app.repositories.users.users_repo import (
    create_user as create_user_repo,
    get_user_by_id as get_user_by_id_repo,
    get_all_users as get_all_users_repo,
    update_user as update_user_repo,
    delete_user as delete_user_repo
)


def create_user(user: UserCreate, db: Session) -> User:
    """
    Creates a new user.
    """
    return create_user_repo(user, db)


def get_user_by_id(user_id: str, db: Session) -> Optional[User]:
    """
    Retrieves a user by their ID.
    """
    return get_user_by_id_repo(user_id, db)


def get_all_users(db: Session) -> List[User]:
    """
    Retrieves all users.
    """
    return get_all_users_repo(db)


def update_user(user_id: str, user_data: UserUpdate, db: Session) -> Optional[User]:
    """
    Updates an existing user.
    """
    return update_user_repo(user_id, user_data, db)


def delete_user(user_id: str, db: Session) -> bool:
    """
    Deletes a user by ID.
    """
    return delete_user_repo(user_id, db)

