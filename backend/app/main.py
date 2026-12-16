from fastapi import FastAPI

# Register ORM models before importing routers that use them.
import app.infrastructure.database.models  # noqa: F401
from app.api.v1.router import api_router as v1_router
from app.core.exceptions import register_error_handlers


def create_app() -> FastAPI:
    app = FastAPI(title="tennis-q")
    register_error_handlers(app)
    app.include_router(v1_router, prefix="/v1")

    return app
