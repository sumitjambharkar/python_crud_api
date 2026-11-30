from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


# CREATE USER
def create_user(db: Session, user: UserCreate):

    db_user = User(
        name=user.name,
        email=str(user.email),
        age=user.age
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


# GET ALL USERS
def get_users(db: Session):

    return db.query(User).order_by(User.id).all()


# GET SINGLE USER
def get_user(db: Session, user_id: int):

    return db.query(User).filter(
        User.id == user_id
    ).first()


# UPDATE USER
def update_user(
    db: Session,
    user_id: int,
    user_data: UserUpdate
):

    db_user = get_user(db, user_id)

    if db_user is None:
        return None

    update_data = user_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():

        if key == "email" and value is not None:
            value = str(value)

        setattr(db_user, key, value)

    db.commit()
    db.refresh(db_user)

    return db_user


# DELETE USER
def delete_user(db: Session, user_id: int):

    db_user = get_user(db, user_id)

    if db_user is None:
        return None

    db.delete(db_user)
    db.commit()

    return db_user