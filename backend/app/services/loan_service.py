from datetime import datetime, timedelta
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from app.repositories.loan_repository import LoanRepository
from app.repositories.book_repository import BookRepository
from app.repositories.member_repository import MemberRepository
from app.models import Loan, Book
from app.schemas import LoanCreate, LoanResponse
from app.config import settings
from fastapi import HTTPException
import logging
import traceback

class LoanService:
    def __init__(self, loan_repo: LoanRepository, book_repo: BookRepository, member_repo: MemberRepository, db: Session):
        self.loan_repo = loan_repo
        self.book_repo = book_repo
        self.member_repo = member_repo
        self.db = db
        self.logger = logging.getLogger(__name__)

    def borrow_book(self, member_id: int, book_id: int) -> LoanResponse:
        try:
            self.logger.info(f"Attempting to borrow book: member_id={member_id}, book_id={book_id}")
            # Lock the book row for update to prevent concurrent borrow
            book = self.db.query(self.book_repo.db.query(Book).filter(Book.id == book_id).subquery()).with_for_update().first()
            if not book:
                self.logger.info("Book not found")
                raise HTTPException(status_code=404, detail="Book not found")
            if book.available_copies <= 0:
                self.logger.info("No copies available")
                raise HTTPException(status_code=400, detail="No copies available")

            member = self.member_repo.get_by_id(member_id)
            if not member:
                self.logger.info("Member not found")
                raise HTTPException(status_code=404, detail="Member not found")
            if member.membership_status != "active":
                self.logger.info("Member is not active")
                raise HTTPException(status_code=400, detail="Member is not active")

            # Check if member already has an active loan for this book
            active_loan = self.db.query(Loan).filter(
                Loan.member_id == member_id,
                Loan.book_id == book_id,
                Loan.returned_at.is_(None)
            ).first()
            if active_loan:
                self.logger.info("Member already has an active loan for this book")
                raise HTTPException(status_code=400, detail="Member already has an active loan for this book")

            now = datetime.utcnow()
            due_date = now + timedelta(days=settings.DEFAULT_LOAN_DAYS)
            loan = Loan(member_id=member_id, book_id=book_id, borrowed_at=now, due_at=due_date, status="borrowed")
            book.available_copies -= 1
            self.db.add(loan)
            self.db.commit()
            self.db.refresh(loan)
            self.logger.info(f"Loan object after creation: {loan.__dict__}")
            try:
                response = LoanResponse.model_validate(loan)
                self.logger.info(f"LoanResponse conversion successful: {response}")
                self.logger.info(f"Book borrowed successfully: loan_id={loan.id}")
                return response
            except Exception as e:
                self.logger.error(f"LoanResponse conversion failed: {e}\n{traceback.format_exc()}")
                raise HTTPException(status_code=500, detail=f"LoanResponse conversion failed: {e}")
        except SQLAlchemyError as e:
            self.db.rollback()
            self.logger.error(f"Database error: {str(e)}\n{traceback.format_exc()}")
            raise HTTPException(status_code=500, detail="Database error")
        except HTTPException as e:
            self.db.rollback()
            raise
        except Exception as e:
            self.db.rollback()
            self.logger.error(f"Unexpected error: {str(e)}\n{traceback.format_exc()}")
            raise HTTPException(status_code=500, detail="Internal server error")

    def return_book(self, loan_id: int) -> LoanResponse:
        try:
            self.logger.info(f"Attempting to return book for loan_id={loan_id}")
            loan = self.loan_repo.get_by_id(loan_id)
            if not loan:
                self.logger.info("Loan not found")
                raise HTTPException(status_code=404, detail="Loan not found")
            if loan.returned_at:
                self.logger.info("Book already returned")
                raise HTTPException(status_code=400, detail="Book already returned")
            now = datetime.utcnow()
            loan.returned_at = now
            if now > loan.due_at:
                days_overdue = (now - loan.due_at).days
                loan.fine_amount = days_overdue * settings.FINE_PER_DAY
            loan.status = "returned"
            book = self.book_repo.get_by_id(loan.book_id)
            if book:
                book.available_copies += 1
            self.db.commit()
            self.db.refresh(loan)
            self.logger.info(f"Book returned successfully: loan_id={loan_id}")
            return LoanResponse.model_validate(loan)
        except SQLAlchemyError as e:
            self.db.rollback()
            self.logger.error(f"Database error: {str(e)}\n{traceback.format_exc()}")
            raise HTTPException(status_code=500, detail="Database error")
        except HTTPException as e:
            self.db.rollback()
            raise
        except Exception as e:
            self.db.rollback()
            self.logger.error(f"Unexpected error: {str(e)}\n{traceback.format_exc()}")
            raise HTTPException(status_code=500, detail="Internal server error")

    def get_member_loans(self, member_id: int, active_only: bool = False) -> list:
        self.logger.info(f"Fetching loans for member_id={member_id}, active_only={active_only}")
        loans = self.loan_repo.get_member_loans(member_id, active_only)
        return [LoanResponse.model_validate(loan) for loan in loans]

    def list_loans(self, skip: int = 0, limit: int = 100) -> list:
        self.logger.info(f"Listing loans: skip={skip}, limit={limit}")
        loans = self.loan_repo.list(skip, limit)
        return [LoanResponse.model_validate(loan) for loan in loans]
