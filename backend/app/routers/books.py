from typing import List

from app.builders.book_builder import BookBuilder
from app.database import get_db
from app.logging_config import get_logger
from app.models import Book
from app.repositories.book_repository import BookRepository
from app.schemas import BookCreate, BookUpdate, BookResponse
from app.services.book_service import BookService
from app.validators.field_validators import validate_book_fields
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

router = APIRouter()
logger = get_logger(__name__)

@router.post("/", response_model=BookResponse, status_code=201)
def create_book(book: BookCreate, db: Session = Depends(get_db)) -> BookResponse:
    service = BookService(BookRepository(db))
    return service.create_book(book, db)

@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)) -> BookResponse:
    service = BookService(BookRepository(db))
    return service.get_book(book_id, db)

@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book_update: BookUpdate, db: Session = Depends(get_db)) -> BookResponse:
    service = BookService(BookRepository(db))
    return service.update_book(book_id, book_update, db)

@router.get("/", response_model=List[BookResponse])
def list_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> List[BookResponse]:
    service = BookService(BookRepository(db))
    return service.list_books(skip, limit, db)

@router.delete("/{book_id}", status_code=204)
def delete_book(book_id: int, db: Session = Depends(get_db)) -> None:
    service = BookService(BookRepository(db))
    return service.delete_book(book_id, db)
