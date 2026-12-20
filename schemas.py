from datetime import date
from pydantic import BaseModel, EmailStr, field_validator


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TransactionCreate(BaseModel):
    title: str
    amount: float
    type: str
    category: str
    date: date

    @field_validator("amount")
    @classmethod
    def check_amount(cls, value):
        if value <= 0:
            raise ValueError("amount must be a positive number")
        return value

    @field_validator("type")
    @classmethod
    def check_type(cls, value):
        if value not in ("income", "expense"):
            raise ValueError('type must be either "income" or "expense"')
        return value


class TransactionResponse(BaseModel):
    id: int
    title: str
    amount: float
    type: str
    category: str
    date: date
    owner_id: int

    class Config:
        from_attributes = True
