from fastapi import Request, FastAPI
from fastapi.responses import JSONResponse
from app.exceptions import LibraryException

def add_library_exception_handler(app: FastAPI):
    @app.exception_handler(LibraryException)
    async def library_exception_handler(request: Request, exc: LibraryException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.message}
        )

