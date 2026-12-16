from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.errors import DomainError


def error_response(status: int, code: str, message: str) -> JSONResponse:
    body = {"error": {"code": code, "message": message}}
    return JSONResponse(
        body,
        status_code=status,
    )


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(DomainError)
    async def domain_error(request: Request, exc: DomainError):
        return error_response(status=exc.status, code=exc.code, message=str(exc))
