# backend/app/repositories/loan_repository.py
from sqlalchemy.orm import Session
from ..models import Loan

class LoanRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, loan_id: int):
        return self.db.query(Loan).filter(Loan.id == loan_id).first()

    def create(self, loan: Loan):
        self.db.add(loan)
        self.db.commit()
        self.db.refresh(loan)
        return loan

    def list(self, skip: int = 0, limit: int = 100):
        return self.db.query(Loan).offset(skip).limit(limit).all()

    def update(self, loan: Loan):
        self.db.commit()
        self.db.refresh(loan)
        return loan

    def get_member_loans(self, member_id: int, active_only: bool = False):
        query = self.db.query(Loan).filter(Loan.member_id == member_id)
        if active_only:
            query = query.filter(Loan.returned_at.is_(None))
        return query.order_by(Loan.borrowed_at.desc()).all()
