from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..database import get_async_session
from ..models import User
from ..schemas import UserCreate, UserResponse
from ..auth import create_access_token, hash_password, verify_password

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/register", response_model=UserResponse)
async def register_user(
    user_in: UserCreate,
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(
        select(User).where(User.telegram_id == user_in.telegram_id)
    )
    existing_user = result.scalar_one_or_none()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already exists",
        )

    password_hash = None
    if user_in.password:
        password_hash = hash_password(user_in.password)

    db_user = User(
        telegram_id=user_in.telegram_id,
        username=user_in.username,
        password_hash=password_hash,
    )
    session.add(db_user)
    await session.commit()
    await session.refresh(db_user)
    return db_user


@router.post("/login")
async def login(
    telegram_id: str,
    password: str,
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(
        select(User).where(User.telegram_id == telegram_id)
    )
    user = result.scalar_one_or_none()
    if not user or not user.password_hash:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )

    if not verify_password(password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )

    access_token = create_access_token(data={"sub": user.telegram_id})
    return {"access_token": access_token, "token_type": "bearer"}