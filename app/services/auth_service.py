from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.user import User
from app.utils.hashing import verify_password, hash_password
from app.utils.jwt import create_access_token


class AuthService:

    @staticmethod
    def login(db: Session, email: str, password: str):

        user = db.query(User).filter(
            User.email == email
        ).first()

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        if not verify_password(password, user.password):
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        access_token = create_access_token(
            data={
                "sub": user.email,
                "role": user.role
            }
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }