import asyncio
from logging.config import fileConfig
from multiprocessing import connection
from sqlalchemy import pool, engine_from_config
from sqlalchemy.ext.asyncio import async_engine_from_config
from alembic import context

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.database import Base
from app.models import User, Habit, HabitLog  # noqa

def get_url():
    return os.getenv("DATABASE_URL")

def run_migrations_online():
    connectable = async_engine_from_config(
        engine_from_config(
            context.config.get_section(context.config.config_ini_section),
            prefix="sqlalchemy.",
            poolclass=pool.NullPool,
        ),
    )

    async def run(connection):
        context.configure(
            connection=connection,
            target_metadata=Base.metadata,
            compare_type=True,
        )
        with context.begin_transaction():
            context.run_migrations()

    asyncio.run(run(connection))
