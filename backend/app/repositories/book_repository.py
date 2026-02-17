from sqlalchemy.orm import Session
from ..models import Book

class BookRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, book_id: int):
        return self.db.query(Book).filter(Book.id == book_id).first()

    def create(self, book_data):
        db_book = Book(**book_data)
        self.db.add(db_book)
        self.db.commit()
        self.db.refresh(db_book)
        return db_book

    def update(self, book: Book):
        self.db.commit()
        self.db.refresh(book)
        return book

    def update_by_id(self, book_id: int, book_update):
        book = self.get_by_id(book_id)
        if not book:
            return None
        for key, value in book_update.items():
            setattr(book, key, value)
        self.db.commit()
        self.db.refresh(book)
        return book

    def list(self, skip: int = 0, limit: int = 100):
        return self.db.query(Book).offset(skip).limit(limit).all()

    def delete_by_id(self, book_id: int):
        book = self.get_by_id(book_id)
        if not book:
            return None
        self.db.delete(book)
        self.db.commit()
        return True
