from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.database import engine, Base, init_db
from app.config import settings
from app.routers import members, books, loans
from app.exceptions import LibraryException
from app.api_exception_handler import add_library_exception_handler

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="Production-ready Library Management API"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

add_library_exception_handler(app)

@app.exception_handler(LibraryException)
async def library_exception_handler(request: Request, exc: LibraryException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.__class__.__name__, "message": exc.message}
    )

# Include routers
app.include_router(members.router, prefix="/api/v1/members", tags=["Members"])
app.include_router(books.router, prefix="/api/v1/books", tags=["Books"])
app.include_router(loans.router, prefix="/api/v1/loans", tags=["Loans"])

@app.get("/")
def root():
    return {"name": settings.APP_NAME, "version": settings.VERSION, "status": "running"}

@app.get("/health")
def health():
    return {"status": "healthy"}
