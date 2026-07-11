from datetime import datetime

from pydantic import BaseModel, ConfigDict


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

    # Milestone 11 - Email Thread Detection
    thread_id: str | None

    created_at: datetime

    container_number: str | None
    booking_number: str | None
    bill_of_lading: str | None
    port: str | None
    eta: str | None

    # Generic validation output
    missing_fields: str | None

    # Category-aware missing information
    missing_information: str | None

    # AI generated reply
    auto_reply: str | None