from app.repositories.member_repository import MemberRepository
from app.models import Member
from app.schemas import MemberCreate, MemberUpdate, MemberResponse
from app.builders.member_builder import MemberBuilder
from app.validators.field_validators import validate_member_fields
from app.exceptions import ResourceNotFoundException, ResourceAlreadyExistsException, ValidationException
from app.logging_config import get_logger
import traceback

class MemberService:
    def __init__(self, member_repo: MemberRepository):
        self.member_repo = member_repo
        self.logger = get_logger(__name__)

    def create_member(self, member_data: MemberCreate, db):
        self.logger.info(f"Attempting to create member: {member_data.email}")
        validate_member_fields(member_data.name, member_data.email)
        if db.query(Member).filter(Member.email == member_data.email).first():
            self.logger.info(f"Rejected member creation: email already exists {member_data.email}")
            raise ResourceAlreadyExistsException("Member", "email", member_data.email)
        db_member = MemberBuilder(member_data).build()
        db.add(db_member)
        db.commit()
        db.refresh(db_member)
        self.logger.info(f"Member created successfully: {db_member.id}")
        return MemberResponse.model_validate(db_member)

    def get_member(self, member_id: int, db):
        self.logger.info(f"Fetching member with id: {member_id}")
        member = db.query(Member).filter(Member.id == member_id).first()
        if not member:
            self.logger.info(f"Member not found: {member_id}")
            raise ResourceNotFoundException("Member", member_id)
        return MemberResponse.model_validate(member)

    def update_member(self, member_id: int, member_update: MemberUpdate, db):
        self.logger.info(f"Attempting to update member: {member_id}")
        member = db.query(Member).filter(Member.id == member_id).first()
        if not member:
            self.logger.info(f"Member not found for update: {member_id}")
            raise ResourceNotFoundException("Member", member_id)
        update_data = member_update.model_dump(exclude_unset=True)
        if 'name' in update_data or 'email' in update_data:
            validate_member_fields(
                update_data.get('name', member.name),
                update_data.get('email', member.email)
            )
        try:
            for key, value in update_data.items():
                try:
                    setattr(member, key, value)
                except AttributeError as e:
                    self.logger.error(f"Failed to set attribute '{key}' on Member(id={member_id}): {e}\n{traceback.format_exc()}")
                    raise ValidationException(f"Cannot update field '{key}': {e}")
            db.commit()
            db.refresh(member)
            self.logger.info(f"Member updated successfully: {member_id}")
            return MemberResponse.model_validate(member)
        except Exception as e:
            self.logger.error(f"Exception during member update: {e}\n{traceback.format_exc()}")
            raise ValidationException("Internal server error. Please check the logs for details.")

    def list_members(self, skip: int = 0, limit: int = 100, db=None):
        self.logger.info(f"Listing members: skip={skip}, limit={limit}")
        members = db.query(Member).offset(skip).limit(limit).all()
        return [MemberResponse.model_validate(m) for m in members]

    def delete_member(self, member_id: int, db):
        self.logger.info(f"Attempting to delete member: {member_id}")
        member = db.query(Member).filter(Member.id == member_id).first()
        if not member:
            self.logger.info(f"Member not found for deletion: {member_id}")
            raise ResourceNotFoundException("Member", member_id)
        db.delete(member)
        db.commit()
        self.logger.info(f"Member deleted successfully: {member_id}")
