from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class MemberBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    phone: Optional[str] = None
    address: Optional[str] = None

class MemberCreate(MemberBase):
    pass

class MemberUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    membership_status: Optional[str] = None

class MemberResponse(MemberBase):
    id: int
    membership_status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class BookBase(BaseModel):
    title: str
    author: str
    isbn: str
    published_year: Optional[int] = None
    genre: Optional[str] = None
    total_copies: int = 1

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    isbn: Optional[str] = None
    published_year: Optional[int] = None
    genre: Optional[str] = None
    total_copies: Optional[int] = None

class BookResponse(BookBase):
    id: int
    available_copies: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class LoanCreate(BaseModel):
    member_id: int
    book_id: int

class LoanResponse(BaseModel):
    id: int
    member_id: int
    book_id: int
    borrowed_at: datetime
    due_at: datetime
    returned_at: Optional[datetime]
    status: str
    fine_amount: float

    class Config:
        from_attributes = True
