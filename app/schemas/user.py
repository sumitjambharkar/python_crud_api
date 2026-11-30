from pydantic import (
    BaseModel,
    EmailStr,
    ConfigDict,
    Field
)

from typing import Optional


# Create User Schema
class UserCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    email: EmailStr

    age: Optional[int] = Field(default=None, ge=0)


# Update User Schema
class UserUpdate(BaseModel):

    name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    email: Optional[EmailStr] = None

    age: Optional[int] = Field(default=None, ge=0)


# Response Schema
class UserResponse(BaseModel):

    id: int
    name: str
    email: EmailStr
    age: Optional[int] = None

    model_config = ConfigDict(
        from_attributes=True
    )