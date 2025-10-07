from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.lending_system import models
from src.lending_system.db.session import Base
from datetime import date

class Transaction(Base):

    __tablename__ = 'transactions'

    id : Mapped[int] = mapped_column(primary_key= True)
    loan_id : Mapped[int] = mapped_column(ForeignKey('loans.id'))
    amount_paid : Mapped[int] = mapped_column(nullable= False)
    payment_date : Mapped[date] = mapped_column(default=date.today)

    loan : Mapped['models.loan_details.Loan'] = relationship(back_populates='transactions')