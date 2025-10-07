from pydantic import BaseModel


class NotificationDetails(BaseModel):
    id : int
    offer_id : int
    notification : str