from src.lending_system.db.session import Base
from src.lending_system import models
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey


class Notification(Base):
    __tablename__ = 'notifications'

    id : Mapped[int] = mapped_column(primary_key= True)
    user_id : Mapped[int] = mapped_column(ForeignKey('users.id'))
    offer_id : Mapped[int] = mapped_column(ForeignKey('offers.id'))
    notification : Mapped[str] = mapped_column(nullable= False)

    user : Mapped['models.users.User'] = relationship(back_populates= 'notifications')
    offer : Mapped['models.loan_offer.Offer'] = relationship()