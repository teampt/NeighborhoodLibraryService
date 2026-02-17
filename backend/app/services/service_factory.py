from ..repositories.loan_repository import LoanRepository
from ..repositories.book_repository import BookRepository
from ..repositories.member_repository import MemberRepository
from .loan_service import LoanService
from .book_service import BookService
from .member_service import MemberService

class ServiceFactory:
    @staticmethod
    def create_loan_service(db):
        loan_repo = LoanRepository(db)
        book_repo = BookRepository(db)
        member_repo = MemberRepository(db)
        return LoanService(loan_repo, book_repo, member_repo, db)

    @staticmethod
    def create_book_service(db):
        book_repo = BookRepository(db)
        return BookService(book_repo)

    @staticmethod
    def create_member_service(db):
        member_repo = MemberRepository(db)
        return MemberService(member_repo)
