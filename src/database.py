import os
from pathlib import Path

from sqlalchemy import event
from sqlalchemy.pool import NullPool
from sqlmodel import SQLModel, create_engine

_default_db = Path(__file__).resolve().parent.parent / "database.db"
database_url = os.getenv("DATABASE_URL", f"sqlite:///{_default_db.as_posix()}")

connect_args: dict = {}
engine_kwargs: dict = {}

if database_url.startswith("sqlite"):
    connect_args = {"check_same_thread": False, "timeout": 30}
    engine_kwargs["poolclass"] = NullPool

engine = create_engine(database_url, connect_args=connect_args, **engine_kwargs)


if database_url.startswith("sqlite"):

    @event.listens_for(engine, "connect")
    def _set_sqlite_pragma(dbapi_connection, _connection_record) -> None:
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA journal_mode=WAL")
        cursor.execute("PRAGMA busy_timeout=30000")
        cursor.close()


def create_db_and_tables() -> None:
    from . import models  # noqa: F401 — 确保所有表模型已注册

    SQLModel.metadata.create_all(engine)
