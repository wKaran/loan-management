from sqlalchemy.orm import Session
from src.lending_system.models.notifications import Notification
from src.lending_system.models.loan_offer import Offer


class NotifyRepo:

    @staticmethod
    def read_notifications(user_id:int, db: Session):
        notifications = db.query(Notification).filter(Notification.user_id == user_id).all()
        return notifications

    @staticmethod
    def close_notification(offer: Offer, db: Session):
        message = f"Your Offer(ID: {offer.id}) for Request(ID: {offer.request_id}) has been closed!"
        notification = Notification(user_id = offer.lender_id, offer_id = offer.id, notification = message)
        db.add(notification)
        db.commit()
        db.refresh(notification)
    
    @staticmethod
    def accept_notification(offer: Offer, db: Session):
        message = f"Your Offer(ID: {offer.id}) for Request(ID: {offer.request_id}) has been accepted!"
        notification = Notification(user_id = offer.lender_id, offer_id = offer.id, notification = message)
        db.add(notification)
        db.commit()
        db.refresh(notification)