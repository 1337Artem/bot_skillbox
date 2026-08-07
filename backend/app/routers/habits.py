from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from datetime import date

from ..database import get_async_session
from ..models import User, Habit, HabitLog
from ..schemas import HabitCreate, HabitUpdate, HabitResponse, HabitLogResponse
from ..dependencies import get_current_user

router = APIRouter(prefix="/habits", tags=["Habits"])


@router.post("/", response_model=HabitResponse)
async def create_habit(
    habit_in: HabitCreate,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session),
):
    if habit_in.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not allowed to create habits for other users",
        )

    habit = Habit(**habit_in.model_dump())
    session.add(habit)
    await session.commit()
    await session.refresh(habit)
    return habit


@router.get("/me", response_model=list[HabitResponse])
async def list_my_habits(
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(
        select(Habit).where(Habit.user_id == current_user.id)
    )
    habits = result.scalars().all()
    return habits


@router.get("/{habit_id}", response_model=HabitResponse)
async def get_habit(
    habit_id: int,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(
        select(Habit).where(Habit.id == habit_id, Habit.user_id == current_user.id)
    )
    habit = result.scalar_one_or_none()
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return habit


@router.put("/{habit_id}", response_model=HabitResponse)
async def update_habit(
    habit_id: int,
    habit_in: HabitUpdate,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(
        select(Habit).where(Habit.id == habit_id, Habit.user_id == current_user.id)
    )
    habit = result.scalar_one_or_none()
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")

    for field, value in habit_in.model_dump(exclude_unset=True).items():
        setattr(habit, field, value)

    await session.commit()
    await session.refresh(habit)
    return habit


@router.delete("/{habit_id}")
async def delete_habit(
    habit_id: int,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(
        select(Habit).where(Habit.id == habit_id, Habit.user_id == current_user.id)
    )
    habit = result.scalar_one_or_none()
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")

    await session.delete(habit)
    await session.commit()
    return {"detail": "Habit deleted"}


@router.post("/{habit_id}/mark", response_model=HabitLogResponse)
async def mark_habit(
    habit_id: int,
    completed: bool = True,
    current_user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(
        select(Habit).where(Habit.id == habit_id, Habit.user_id == current_user.id)
    )
    habit = result.scalar_one_or_none()
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")

    log = HabitLog(
        habit_id=habit.id,
        date=date.today(),
        completed=completed,
    )
    session.add(log)

    if completed:
        habit.completed_count += 1

    await session.commit()
    await session.refresh(log)
    return log