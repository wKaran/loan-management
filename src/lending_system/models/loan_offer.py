from src.lending_system.db.session import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from datetime import datetime
from src.lending_system import models

class Offer(Base):
    __tablename__ = 'offers'

    id : Mapped[int] = mapped_column(primary_key= True)
    lender_id : Mapped[int] = mapped_column(ForeignKey('users.id'))
    request_id : Mapped[int] = mapped_column(ForeignKey('requests.id'))
    amount : Mapped[float] = mapped_column(nullable=False)
    interest : Mapped[float] = mapped_column(server_default='5.0')
    duration : Mapped[int] = mapped_column(nullable=False)
    status : Mapped[str] = mapped_column(default='active')

    request : Mapped['models.loan_request.Request'] = relationship(back_populates='offers')
    user : Mapped['models.users.User'] = relationship(back_populates='offers')
    notifications : Mapped[list['models.notifications.Notification']] = relationship(back_populates='offer')

    created_at : Mapped[datetime] = mapped_column(default=datetime.utcnow)
    updated_at : Mapped[datetime] = mapped_column(default=datetime.utcnow)