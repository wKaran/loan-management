from fastapi import APIRouter, Depends
from src.lending_system.db.session import get_db
from src.lending_system.repository.lending import LendingRepo
from src.lending_system.repository.notification import NotifyRepo
from src.lending_system.schemas.offer import MakeOffer, BaseOffer
from src.lending_system.schemas.request import RequestDetails
from src.lending_system.schemas.loan import LendedLoan
from src.lending_system.schemas.notification import NotificationDetails
from src.lending_system.services.authentication import Authentication as auth


router = APIRouter(tags=['Lender'], dependencies=[Depends(auth.authorization(['lender']))])

@router.get('/request', response_model=list[RequestDetails])
async def borrow_requests(db = Depends(get_db)):
    requests = LendingRepo.read_requests(db)
    return requests

@router.get('/offer/by/{user_id}', response_model=list[BaseOffer])
async def user_offers(user_id = Depends(auth.authorization(['lender'])), db= Depends(get_db)):
    offers = LendingRepo.offers_by_user(user_id, db)
    return offers

@router.post('/offer', response_model=dict)
async def new_offer(offer_details:MakeOffer, user_id =Depends(auth.authorization(['lender'])), db = Depends(get_db)):
    response = LendingRepo.make_offer(user_id, offer_details, db)
    return response

@router.delete('/offer', response_model=dict)
async def delete_offer(offer_id:int, db = Depends(get_db)):
    deleted_offer = LendingRepo.revoke_offer(offer_id, db)
    return deleted_offer

@router.get('/notifications', response_model= list[NotificationDetails])
async def read_notifications(user_id = Depends(auth.authorization(['lender'])), db = Depends(get_db)):
    notifications = NotifyRepo.read_notifications(user_id, db)
    return notifications

@router.get('/loan/by/{user_id}', response_model=list[LendedLoan])
async def lended_loans(user_id = Depends(auth.authorization(['lender'])), db = Depends(get_db)):
    loans = LendingRepo.given_loans(user_id, db)
    return loans