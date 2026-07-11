from pydantic import BaseModel, ConfigDict
from datetime import datetime


class EmailCreate(BaseModel):

    subject: str
    email_body: str
    customer_name: str | None = None


class EmailResponse(BaseModel):

    model_config = ConfigDict(
        from_attributes=True
    )

    id: int

    subject: str | None
    customer_name: str | None

    email_body: str

    category: str | None
    priority: str | None
    sentiment: str | None

    confidence_score: float

    status: str

    created_at: datetime

    container_number: str | None
    booking_number: str | None
    bill_of_lading: str | None
    port: str | None
    eta: str | None

    missing_fields: str | None

    # Milestone 10
    auto_reply: str | None