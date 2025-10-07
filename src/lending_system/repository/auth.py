from src.lending_system.models.users import User
from src.lending_system.schemas.user import UserRegister, Role
from src.lending_system.services.hash_password import PassHash
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException

class AuthRepo:

    @staticmethod
    def register(user_details: UserRegister, role:Role, db:Session):
        try:
            hashed_pass = PassHash.hash(user_details.password)
            user = User(**user_details.model_dump(exclude='password'),role= role.value, password = hashed_pass)
            db.add(user)
            db.commit()
            db.refresh(user)
            return "New user registered successfully!"
        except SQLAlchemyError as e:
            return f"Error encountered: {e}"
        
    @staticmethod
    def validate_user(email: str, password: str, db: Session):
        user = db.query(User).filter(User.email == email).first()
        if user:
            if PassHash.verify(password, user.password):
                return user
            raise HTTPException(status_code=401, detail="Invalid password")
        
        raise HTTPException(status_code=404, detail="User with given mail doesn't exist.")

    @staticmethod
    def authenticated_users(db :Session):
        users = db.query(User).all()
        return users