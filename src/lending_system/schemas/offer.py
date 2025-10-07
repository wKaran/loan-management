from pydantic import BaseModel, Field, ConfigDict

class MakeOffer(BaseModel):
    request_id : int
    amount : float = Field(ge=1)
    interest : float = Field(default = 5.0, ge=5.0)
    duration : int = Field(ge=1, description='Duration to repay the loan (in months).')

class BaseOffer(BaseModel):
    id : int
    amount : float
    interest : float
    duration : int
    lender_id : int
    status : str

class OfferDetails(BaseModel):
    id : int
    request_id : int
    amount : float
    interest : float
    duration : int
    lender_id : int
    status : str

    model_config = ConfigDict(from_attributes=True)