from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas import LoanCreate, LoanResponse
from app.services.service_factory import ServiceFactory
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/borrow", response_model=LoanResponse, status_code=201)
def borrow_book(loan: LoanCreate, db: Session = Depends(get_db)):
    service = ServiceFactory.create_loan_service(db)
    return service.borrow_book(loan.member_id, loan.book_id)

@router.post("/return", response_model=LoanResponse)
def return_book(loan_id: int, db: Session = Depends(get_db)):
    service = ServiceFactory.create_loan_service(db)
    return service.return_book(loan_id)

@router.get("/member/{member_id}", response_model=List[LoanResponse])
def get_member_loans(member_id: int, active_only: bool = False, db: Session = Depends(get_db)):
    service = ServiceFactory.create_loan_service(db)
    return service.get_member_loans(member_id, active_only)

@router.get("/", response_model=List[LoanResponse])
def list_loans(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = ServiceFactory.create_loan_service(db)
    return service.list_loans(skip, limit)
