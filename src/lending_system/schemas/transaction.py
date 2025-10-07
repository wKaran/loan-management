from pydantic import BaseModel, ConfigDict
from datetime import date

class InstallmentInfo(BaseModel):
    id : int
    amount_paid : float
    payment_date : date

    model_config = ConfigDict(from_attributes=True)