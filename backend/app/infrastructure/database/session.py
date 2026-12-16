from functools import lru_cache

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import get_settings


@lru_cache
def get_engine() -> Engine:
    return create_engine(
        str(get_settings().db_url),
        pool_pre_ping=True,  # replace dead connections
        hide_parameters=True,  # keep payloads out of error logs
        connect_args={"connect_timeout": 5},
    )


SessionLocal = sessionmaker(
    bind=get_engine(),
    autoflush=False,
    expire_on_commit=False,
)
