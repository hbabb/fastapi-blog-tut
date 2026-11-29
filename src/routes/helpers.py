from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from src import models


def get_user_or_404(db: Session, user_id: int) -> models.User:
    result = db.execute(select(models.User).where(models.User.id == user_id))
    user = result.scalars().first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return user
