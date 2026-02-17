from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Member
from app.schemas import MemberCreate, MemberUpdate, MemberResponse
from app.services.member_service import MemberService
from app.repositories.member_repository import MemberRepository

router = APIRouter()

@router.post("/", response_model=MemberResponse, status_code=201)
def create_member(member: MemberCreate, db: Session = Depends(get_db)) -> MemberResponse:
    service = MemberService(MemberRepository(db))
    return service.create_member(member, db)

@router.get("/{member_id}", response_model=MemberResponse)
def get_member(member_id: int, db: Session = Depends(get_db)) -> MemberResponse:
    service = MemberService(MemberRepository(db))
    return service.get_member(member_id, db)

@router.put("/{member_id}", response_model=MemberResponse)
def update_member(member_id: int, member_update: MemberUpdate, db: Session = Depends(get_db)) -> MemberResponse:
    service = MemberService(MemberRepository(db))
    return service.update_member(member_id, member_update, db)

@router.get("/", response_model=List[MemberResponse])
def list_members(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> List[MemberResponse]:
    service = MemberService(MemberRepository(db))
    return service.list_members(skip, limit, db)

@router.delete("/{member_id}", status_code=204)
def delete_member(member_id: int, db: Session = Depends(get_db)) -> None:
    service = MemberService(MemberRepository(db))
    return service.delete_member(member_id, db)
