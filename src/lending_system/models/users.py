from src.lending_system.db.session import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from src.lending_system import models

class User(Base):
    __tablename__ = 'users'

    id : Mapped[int] = mapped_column(primary_key= True)
    name : Mapped[str] = mapped_column(nullable= False)
    email : Mapped[str] = mapped_column(nullable= False, unique= True)
    password : Mapped[str] = mapped_column(nullable=False)
    role : Mapped[str] = mapped_column(nullable=False)

    offers : Mapped[list['models.loan_offer.Offer']] = relationship(back_populates='user', cascade='all, delete-orphan')
    requests : Mapped[list['models.loan_request.Request']] = relationship(back_populates='user', cascade='all, delete-orphan')

    # Here I encountered circular import error while using foreign_keys = [models.loan_details.Loan.borrower_id]
    borrowed_loans : Mapped[list['models.loan_details.Loan']] = relationship(back_populates='borrower', foreign_keys= 'Loan.borrower_id')
    lent_loans : Mapped[list['models.loan_details.Loan']] = relationship(back_populates='lender', foreign_keys= 'Loan.lender_id')
    notifications : Mapped[list['models.notifications.Notification']] = relationship()

    created_at : Mapped[datetime] = mapped_column(default=datetime.utcnow)
    updated_at : Mapped[datetime] = mapped_column(default=datetime.utcnow)