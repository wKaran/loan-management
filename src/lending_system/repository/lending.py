from sqlalchemy.orm import Session
from src.lending_system.models.loan_offer import Offer
from src.lending_system.models.users import User
from src.lending_system.models.loan_request import Request
from src.lending_system.schemas.offer import MakeOffer, OfferDetails
from lending_system.repository.borrow import BorrowRepo
from datetime import datetime

class LendingRepo:

    @staticmethod
    def read_offers(req_id:int, db:Session):
        request= BorrowRepo.read_request(req_id, db)
        return request.offers
    
    @staticmethod
    def read_requests(db: Session):
        requests = db.query(Request).filter(Request.status == 'active').all()
        return requests
    
    @staticmethod
    def offers_by_user(user_id: int, db: Session):
        user = db.query(User).filter(User.id == user_id).first()
        return user.offers

    @staticmethod
    def make_offer(user_id:int, offer_details:MakeOffer, db:Session):
        user = db.query(User).filter(User.id == user_id).first()
        request = BorrowRepo.read_request(offer_details.request_id, db)
        if request.amount >= offer_details.amount:
            offer = Offer(**offer_details.model_dump())
            user.offers.append(offer)
            user.updated_at = datetime.utcnow()

            db.commit()
            db.refresh(user)
            db.refresh(offer)
            msg = f"New Offer made for RequestID: {request.id}."
            details = OfferDetails.model_validate(offer)
            return {**details.model_dump(), 'success_msg': msg}
        
        return {'warning_msg': f"Offered amount is greater than Request amount i.e. {request.amount}"}
    
    @staticmethod
    def revoke_offer(offer_id:int, db:Session):
        offer = db.query(Offer).filter(Offer.id == offer_id).first()
        deleted_offer = OfferDetails.model_validate(offer)
        db.delete(offer)
        db.commit()
        return {**deleted_offer.model_dump()}
    
    @staticmethod
    def given_loans(user_id: int, db: Session):
        user = db.query(User).filter(User.id == user_id).first()
        return user.lent_loans