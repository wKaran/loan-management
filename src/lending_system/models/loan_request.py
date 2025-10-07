from src.lending_system.db.session import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.lending_system import models
from datetime import datetime

class Request(Base):
    __tablename__ = 'requests'

    id : Mapped[int] = mapped_column(primary_key= True)
    borrower_id : Mapped[int] = mapped_column(ForeignKey('users.id'))
    amount : Mapped[float] = mapped_column(nullable=False)
    interest : Mapped[float] = mapped_column(server_default='5.0')
    duration : Mapped[int] = mapped_column(nullable=False)
    status : Mapped[str] = mapped_column(default='active')

    offers : Mapped[list['models.loan_offer.Offer']] = relationship(back_populates='request', cascade='all, delete-orphan')
    user : Mapped['models.users.User'] = relationship(back_populates='requests')

    created_at : Mapped[datetime] = mapped_column(default=datetime.utcnow)
    updated_at : Mapped[datetime] = mapped_column(default=datetime.utcnow)