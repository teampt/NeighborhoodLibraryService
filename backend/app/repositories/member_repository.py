from sqlalchemy.orm import Session
from ..models import Member

class MemberRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, member_id: int):
        return self.db.query(Member).filter(Member.id == member_id).first()

    def create(self, member_data):
        db_member = Member(**member_data)
        self.db.add(db_member)
        self.db.commit()
        self.db.refresh(db_member)
        return db_member

    def update_by_id(self, member_id: int, member_update):
        member = self.get_by_id(member_id)
        if not member:
            return None
        for key, value in member_update.items():
            setattr(member, key, value)
        self.db.commit()
        self.db.refresh(member)
        return member

    def list(self, skip: int = 0, limit: int = 100):
        return self.db.query(Member).offset(skip).limit(limit).all()

    def delete_by_id(self, member_id: int):
        member = self.get_by_id(member_id)
        if not member:
            return None
        self.db.delete(member)
        self.db.commit()
        return True
