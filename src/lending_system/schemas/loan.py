from pydantic import BaseModel
from datetime import date

class LoanDetails(BaseModel):
    lender_id : int
    borrower_id : int
    amount : float
    interest : float
    duration : int
    emi : float

class BorrowedLoan(BaseModel):
    id : int
    lender_id : int
    amount : float
    interest : float
    duration : int
    emi : float
    start_date : date
    next_installment_due : date | str
    remaining_amount : float
    remaining_installments : int
    status : str

class LendedLoan(BaseModel):
    id : int
    borrower_id : int
    amount : float
    interest : float
    duration : int
    emi : float
    start_date : date
    next_installment_due : date | str
    remaining_amount : float
    remaining_installments : int
    status : str