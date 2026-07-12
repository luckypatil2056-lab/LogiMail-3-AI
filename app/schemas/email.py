from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

EmailStatus = Literal["New", "Under Review", "Action Taken", "Closed"]


class EmailCreate(BaseModel):
    subject: str = Field(min_length=2, max_length=255)
    email_body: str = Field(min_length=10)
    customer_name: str | None = Field(default=None, max_length=100)

    @field_validator("subject", "email_body")
    @classmethod
    def strip_required_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Value cannot be empty")
        return value

    @field_validator("customer_name")
    @classmethod
    def clean_customer_name(cls, value: str | None) -> str | None:
        return value.strip() if value and value.strip() else None


class EmailStatusUpdate(BaseModel):
    status: EmailStatus


class EmailReplyUpdate(BaseModel):
    auto_reply: str = Field(min_length=1, max_length=10000)


class EmailResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_name: str | None
    subject: str
    email_body: str
    category: str
    priority: str
    priority_reason: str | None
    sentiment: str
    confidence_score: float
    status: str
    thread_id: str | None

    shipment_number: str | None
    container_number: str | None
    booking_number: str | None
    bill_of_lading: str | None
    invoice_number: str | None
    origin: str | None
    destination: str | None
    vessel_or_flight: str | None
    shipment_date: str | None
    eta: str | None
    deadline: str | None
    requested_action: str | None
    cargo_weight: str | None
    commodity: str | None


    missing_information: str | None
    recommended_action: str | None
    auto_reply: str | None
    created_at: datetime
    updated_at: datetime | None


class EmailFilters(BaseModel):
    q: str = ""
    category: str | None = None
    priority: str | None = None
    sentiment: str | None = None
    status: str | None = None
    date_from: date | None = None
    date_to: date | None = None
