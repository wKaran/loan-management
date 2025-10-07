from fastapi import APIRouter, Depends
from src.lending_system.schemas.request import MakeRequest, RequestDetails
from lending_system.repository.borrow import BorrowRepo
from src.lending_system.repository.lending import LendingRepo
from src.lending_system.schemas.offer import BaseOffer, OfferDetails
from src.lending_system.schemas.request import RequestInfo
from src.lending_system.db.session import get_db
from src.lending_system.schemas.loan import BorrowedLoan, LoanDetails
from src.lending_system.schemas.transaction import InstallmentInfo
from src.lending_system.services.authentication import Authentication as auth

router = APIRouter(tags=['Borrower'], dependencies=[Depends(auth.authorization(['borrower']))])

@router.post('/request', response_model= RequestDetails)
async def new_request(loan_details:MakeRequest, user_id = Depends(auth.authorization(['borrower'])), db=Depends(get_db)):
    request = BorrowRepo.make_request(user_id, loan_details, db)
    return request

@router.get('/request/{user_id}', response_model=list[RequestInfo])
async def read_requests(user_id = Depends(auth.authorization(['borrower'])), db= Depends(get_db)):
    requests = BorrowRepo.read_requests(user_id, db)
    return requests

@router.get('/offer', response_model=list[OfferDetails])
async def offers(user_id = Depends(auth.authorization(['borrower'])), db=Depends(get_db)):
    offers = BorrowRepo.offers_to_user(user_id, db)
    return offers

@router.get('/offer/{req_id}', response_model=list[BaseOffer])
async def offer_on_req(req_id: int, db=Depends(get_db)):
    offers = LendingRepo.read_offers(req_id, db)
    return offers

@router.post('/offer/{offer_id}', response_model= LoanDetails)
async def accept_offer(offer_id: int, db=Depends(get_db)):
    loan = BorrowRepo.accept_offer(offer_id, db)
    return loan

@router.get('/{user_id}/loan', response_model=list[BorrowedLoan] | str)
async def read_loans(user_id = Depends(auth.authorization(['borrower'])), db = Depends(get_db)):
    loans = BorrowRepo.user_loans(user_id, db)
    if loans:
        return loans
    return "No active loans"

@router.post('/loan/{loan_id}/pay', response_model=dict)
async def pay_installment(loan_id:int, db = Depends(get_db)):
    response_msg = BorrowRepo.pay_emi(loan_id, db)
    return response_msg

@router.get('/loan/{loan_id}/transactions', response_model=list[InstallmentInfo])
async def read_installments(loan_id: int, db= Depends(get_db)):
    installments = BorrowRepo.loan_transactions(loan_id, db)
    return installments