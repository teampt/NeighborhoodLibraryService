from app.models import Member
from app.schemas import MemberCreate
from typing import Dict, Any

class MemberBuilder:
    def __init__(self, data: MemberCreate):
        self._data = data
        self._member_dict: Dict[str, Any] = self._data.model_dump()

    def set_name(self, name: str):
        self._member_dict['name'] = name
        return self

    def set_email(self, email: str):
        self._member_dict['email'] = email
        return self

    def set_phone(self, phone: str):
        self._member_dict['phone'] = phone
        return self

    def set_address(self, address: str):
        self._member_dict['address'] = address
        return self

    def build(self) -> Member:
        return Member(**self._member_dict)

