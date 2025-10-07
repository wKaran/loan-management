from pydantic import BaseModel, EmailStr, Field, field_validator  # noqa: F401
from enum import Enum

#psycopg2 error: Enum was passed at 'role': <role.LENDER: 'lender'>, Not understood by postgreSQL.
#SOLVED: Use Role.value
class Role(Enum):
    LENDER = 'lender'
    BORROWER = 'borrower'


class UserRegister(BaseModel):
    name : str
    email : EmailStr
    password : str

    # @field_validator('role')
    # @classmethod
    # def role_validator(cls, value:str):
    #     if value.lower() not in ['lender', 'borrower']:
    #         raise ValueError("User can be either 'Lender' or 'Borrower'")
    #     return value.lower()

class UserLogin(BaseModel):
    email : EmailStr
    password : str

class RegisteredUser(BaseModel):
    id : int
    name : str 
    email : EmailStr
    role : str 

class ProfileEdit(BaseModel):
    name : str = Field(default='null')
    email : EmailStr = Field(default='null')
    role : str = Field(default='null')