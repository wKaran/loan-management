from pydantic import BaseModel, Field

class MakeRequest(BaseModel):
    amount : float = Field(ge=1)
    interest : float = Field(default = 5.0, ge=5.0, description= "Minimum interest rate is 5%.")
    duration : int = Field(ge=1, description='Duration to repay the loan (in months).')

class RequestDetails(BaseModel):
    id : int
    amount : float
    interest : float
    duration : int
    borrower_id : int

class RequestInfo(BaseModel):
    id : int
    amount : float
    interest : float
    duration : int
    status : str

class BaseRequest(BaseModel):
    id : int
    amount : float
    interest : float
    duration : int
    status : str
