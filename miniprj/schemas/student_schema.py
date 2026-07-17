from pydantic import BaseModel, EmailStr, Field
from typing import Literal

from schemas.classroom_schema import ClassroomResponse


class StudentCreate(BaseModel):
    student_code: str = Field(min_length=3, max_length=20)
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    age: int = Field(ge=16, le=60)
    gender: Literal["male", "female", "other"]
    class_id: int = Field(ge=1)


class StudentUpdate(BaseModel):
    student_code: str | None = Field(default=None, min_length=3, max_length=20)
    full_name: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = None
    age: int | None = Field(default=None, ge=16, le=60)
    gender: Literal["male", "female", "other"] | None = None
    class_id: int | None = Field(default=None, ge=1)


class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: EmailStr
    age: int
    gender: str
    classroom: ClassroomResponse

    model_config = {
        "from_attributes": True
    }