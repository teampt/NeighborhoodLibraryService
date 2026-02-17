import re
from fastapi import HTTPException

def is_blank(value: str) -> bool:
    return not value or not value.strip()

def is_valid_isbn(isbn: str) -> bool:
    return bool(re.match(r'^[0-9Xx-]{10,13}$', isbn))

def is_valid_email(email: str) -> bool:
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email))

def validate_book_fields(title: str, author: str, isbn: str, total_copies: int):
    if is_blank(title):
        raise HTTPException(status_code=400, detail="Title cannot be blank or spaces only. Please provide a non-empty title.")
    if is_blank(author):
        raise HTTPException(status_code=400, detail="Author cannot be blank or spaces only. Please provide a non-empty author name.")
    if not is_valid_isbn(isbn):
        raise HTTPException(status_code=400, detail="Invalid ISBN format. ISBN should be 10 or 13 digits, optionally with hyphens, e.g., '123456789X' or '978-3-16-148410-0'.")
    if total_copies is None or total_copies < 1:
        raise HTTPException(status_code=400, detail="Total copies must be at least 1. Please provide a positive integer.")

def validate_member_fields(name: str, email: str):
    if is_blank(name):
        raise HTTPException(status_code=400, detail="Name cannot be blank or spaces only.")
    if not is_valid_email(email):
        raise HTTPException(status_code=400, detail="Invalid email format. Email should be a valid email address, e.g., 'user@example.com'.")

