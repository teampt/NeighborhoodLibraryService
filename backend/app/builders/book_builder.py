from app.models import Book
from app.schemas import BookCreate
from typing import Dict, Any

class BookBuilder:
    def __init__(self, data: BookCreate):
        self._data = data
        self._book_dict: Dict[str, Any] = self._data.model_dump()
        self._book_dict['available_copies'] = self._book_dict['total_copies']

    def set_title(self, title: str):
        self._book_dict['title'] = title
        return self

    def set_author(self, author: str):
        self._book_dict['author'] = author
        return self

    def set_isbn(self, isbn: str):
        self._book_dict['isbn'] = isbn
        return self

    def set_total_copies(self, total_copies: int):
        self._book_dict['total_copies'] = total_copies
        self._book_dict['available_copies'] = total_copies
        return self

    def build(self) -> Book:
        return Book(**self._book_dict)

