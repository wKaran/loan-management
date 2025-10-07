from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from sqlalchemy.ext.hybrid import hybrid_property
from src.lending_system.db.session import Base
from src.lending_system import models
from datetime import date, datetime, timedelta


class Loan(Base):

    __tablename__ = 'loans'

    id : Mapped[int] = mapped_column(primary_key=True)
    lender_id : Mapped[int] = mapped_column(ForeignKey('users.id'))
    borrower_id : Mapped[int] = mapped_column(ForeignKey('users.id'))
    amount : Mapped[float] = mapped_column(nullable=False)
    interest : Mapped[float] = mapped_column(nullable=False)
    duration : Mapped[int] = mapped_column(nullable=False)
    emi : Mapped[float] = mapped_column(nullable= False)
    start_date : Mapped[date] = mapped_column(default= date.today)
    status : Mapped[str] = mapped_column(default='active')

    created_at : Mapped[datetime] = mapped_column(default=datetime.utcnow)
    updated_at : Mapped[datetime] = mapped_column(default=datetime.utcnow)

    borrower : Mapped['models.users.User'] = relationship(back_populates= 'borrowed_loans', foreign_keys=[borrower_id])
    lender : Mapped['models.users.User'] = relationship(back_populates= 'lent_loans', foreign_keys=[lender_id])
    transactions : Mapped[list['models.transactions.Transaction']] = relationship(back_populates='loan')


    @hybrid_property
    def next_installment_due(self):
        if self.status == 'active':
            if not self.transactions:
                return self.start_date + timedelta(days=40)
            paid_installments = len(self.transactions)
            return (self.start_date + timedelta(days= 10 + (paid_installments*30)))

        return "Loan has been already paid!"
    
    @hybrid_property
    def remaining_amount(self):
        paid_amount = 0
        for transaction in self.transactions:
            paid_amount += transaction.amount_paid

        total_amount = self.duration * self.emi
        return round((total_amount - paid_amount),0)

    @hybrid_property
    def remaining_installments(self):
        paid_count = len(self.transactions)
        return (self.duration - paid_count)    