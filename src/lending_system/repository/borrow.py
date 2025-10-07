from sqlalchemy.orm import Session
from sqlalchemy import and_
from src.lending_system.models.loan_request import Request
from src.lending_system.models.users import User
from src.lending_system.models.loan_offer import Offer
from src.lending_system.models.loan_details import Loan
from src.lending_system.models.transactions import Transaction
from src.lending_system.services.loan_params import loan_params
from src.lending_system.schemas.request import MakeRequest
from src.lending_system.schemas.transaction import InstallmentInfo
from src.lending_system.repository.notification import NotifyRepo
from datetime import datetime

class BorrowRepo:

    @staticmethod
    def read_request(req_id:int, db:Session) -> Request:
        request = db.query(Request).filter(Request.id == req_id).first()
        return request
    
    @staticmethod
    def read_requests(user_id:int, db: Session) -> list[Request]:
        requests = db.query(Request).filter(Request.borrower_id == user_id).all()
        return requests

    @staticmethod
    def make_request(user_id: int, loan_details:MakeRequest, db:Session):
        user = db.query(User).filter(User.id == user_id).first()
        loan_request = Request(**loan_details.model_dump())
        user.requests.append(loan_request)
        user.updated_at = datetime.utcnow()

        db.commit()
        db.refresh(user)
        db.refresh(loan_request)
        return loan_request

    @staticmethod
    def offers_to_user(user_id:int, db:Session):
        user = db.query(User).filter(User.id == user_id).first()
        requests = user.requests
        offers = []
        for request in requests:
            offers.extend(list(filter(lambda offer : offer.status == 'active', request.offers)))
        
        return offers
    
    @staticmethod
    def offers_on_req(req_id: int, db:Session):
        request = db.query(Request).filter(and_(Request.id == req_id, Request.status == 'active')).first()
        return request.offers
    
    @staticmethod
    def accept_offer(offer_id:int, db:Session):
        accepted_offer = db.query(Offer).filter(Offer.id == offer_id).first()
        request = db.query(Request).filter(Request.id == accepted_offer.request_id).first()
        other_offers = db.query(Offer).filter(and_(Offer.request_id == request.id, Offer.id != offer_id)).all()

        accepted_offer.status = 'accepted'
        NotifyRepo.accept_notification(accepted_offer, db)

        for offer in other_offers:
            offer.status = 'closed'
            NotifyRepo.close_notification(offer, db)
            
        request.status = 'closed'
        
        params = loan_params(request, accepted_offer)
        loan = Loan(**params.model_dump())
        request.updated_at = datetime.utcnow()
        accepted_offer.updated_at = datetime.utcnow()

        db.add(loan)
        db.commit()
        db.refresh(request)
        db.refresh(accepted_offer)
        db.refresh(loan)

        return loan
    
    @staticmethod
    def user_loans(user_id: int, db: Session):
        user = db.query(User).filter(User.id == user_id).first()
        return user.borrowed_loans
    
    @staticmethod
    def pay_emi(loan_id: int, db: Session):
        loan = db.query(Loan).filter(Loan.id == loan_id).first()
        if loan.remaining_installments == 0:
            return {'warning_msg' : "Loan has been already paid!"}
        installment = Transaction(amount_paid = loan.emi)
        loan.transactions.append(installment)
        loan.updated_at = datetime.utcnow()

        db.commit()
        db.refresh(loan)
        db.refresh(installment)

        if loan.remaining_installments == 0:
            loan.status = "paid"
            loan.updated_at = datetime.utcnow()
            db.commit()

        msg = f"Installment done for {len(loan.transactions)} month."
        installment_info = InstallmentInfo.model_validate(installment)
        return {**installment_info.model_dump(), 'success_msg' : msg}
    
    @staticmethod
    def loan_transactions(loan_id: int, db: Session):
        loan = db.query(Loan).filter(Loan.id == loan_id).first()
        return loan.transactions