from app.repositories.book_repository import BookRepository
from app.models import Book
from app.schemas import BookCreate, BookUpdate, BookResponse
from app.builders.book_builder import BookBuilder
from app.validators.field_validators import validate_book_fields
from fastapi import HTTPException
from app.logging_config import get_logger
import traceback

class BookService:
    def __init__(self, book_repo: BookRepository):
        self.book_repo = book_repo
        self.logger = get_logger(__name__)

    def create_book(self, book_data: BookCreate, db):
        self.logger.info(f"Attempting to create book: {book_data.title} (ISBN: {book_data.isbn})")
        validate_book_fields(book_data.title, book_data.author, book_data.isbn, book_data.total_copies)
        if db.query(Book).filter(Book.isbn == book_data.isbn).first():
            self.logger.info(f"Rejected book creation: ISBN already exists {book_data.isbn}")
            raise HTTPException(status_code=400, detail="ISBN already exists")
        db_book = BookBuilder(book_data).build()
        db.add(db_book)
        db.commit()
        db.refresh(db_book)
        self.logger.info(f"Book created successfully: {db_book.id}")
        return BookResponse.model_validate(db_book)

    def get_book(self, book_id: int, db):
        self.logger.info(f"Fetching book with id: {book_id}")
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            self.logger.info(f"Book not found: {book_id}")
            raise HTTPException(status_code=404, detail="Book not found")
        return BookResponse.model_validate(book)

    def update_book(self, book_id: int, book_update: BookUpdate, db):
        self.logger.info(f"Attempting to update book: {book_id}")
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            self.logger.info(f"Book not found for update: {book_id}")
            raise HTTPException(status_code=404, detail="Book not found")
        update_data = book_update.model_dump(exclude_unset=True)
        if 'title' in update_data or 'author' in update_data or 'isbn' in update_data or 'total_copies' in update_data:
            validate_book_fields(
                update_data.get('title', book.title),
                update_data.get('author', book.author),
                update_data.get('isbn', book.isbn),
                update_data.get('total_copies', book.total_copies)
            )
        try:
            for key, value in update_data.items():
                try:
                    setattr(book, key, value)
                except AttributeError as e:
                    self.logger.error(f"Failed to set attribute '{key}' on Book(id={book_id}): {e}\n{traceback.format_exc()}")
                    raise HTTPException(status_code=400, detail=f"Cannot update field '{key}': {e}")
            db.commit()
            db.refresh(book)
            self.logger.info(f"Book updated successfully: {book_id}")
            return BookResponse.model_validate(book)
        except Exception as e:
            self.logger.error(f"Exception during book update: {e}\n{traceback.format_exc()}")
            raise HTTPException(status_code=500, detail="Internal server error. Please check the logs for details.")

    def list_books(self, skip: int = 0, limit: int = 100, db=None):
        self.logger.info(f"Listing books: skip={skip}, limit={limit}")
        books = db.query(Book).offset(skip).limit(limit).all()
        return [BookResponse.model_validate(b) for b in books]

    def delete_book(self, book_id: int, db):
        self.logger.info(f"Attempting to delete book: {book_id}")
        book = db.query(Book).filter(Book.id == book_id).first()
        if not book:
            self.logger.info(f"Book not found for deletion: {book_id}")
            raise HTTPException(status_code=404, detail="Book not found")
        db.delete(book)
        db.commit()
        self.logger.info(f"Book deleted successfully: {book_id}")
