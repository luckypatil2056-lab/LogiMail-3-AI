from datetime import datetime, timezone

from sqlalchemy import DateTime, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.database import Base


def utc_now() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Email(Base):
    __tablename__ = "emails"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    customer_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
    subject: Mapped[str] = mapped_column(String(255), nullable=False)
    email_body: Mapped[str] = mapped_column(Text, nullable=False)

    category: Mapped[str] = mapped_column(String(100), default="General Enquiry", index=True)
    priority: Mapped[str] = mapped_column(String(20), default="Low", index=True)
    priority_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    sentiment: Mapped[str] = mapped_column(String(20), default="Neutral", index=True)
    confidence_score: Mapped[float] = mapped_column(Float, default=0.0)
    status: Mapped[str] = mapped_column(String(30), default="New", index=True)
    thread_id: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)

    shipment_number: Mapped[str | None] = mapped_column(String(50), nullable=True)
    container_number: Mapped[str | None] = mapped_column(String(20), nullable=True)
    booking_number: Mapped[str | None] = mapped_column(String(50), nullable=True)
    bill_of_lading: Mapped[str | None] = mapped_column(String(50), nullable=True)
    invoice_number: Mapped[str | None] = mapped_column(String(50), nullable=True)
    origin: Mapped[str | None] = mapped_column(String(120), nullable=True)
    destination: Mapped[str | None] = mapped_column(String(120), nullable=True)
    vessel_or_flight: Mapped[str | None] = mapped_column(String(120), nullable=True)
    shipment_date: Mapped[str | None] = mapped_column(String(80), nullable=True)
    eta: Mapped[str | None] = mapped_column(String(80), nullable=True)
    deadline: Mapped[str | None] = mapped_column(String(120), nullable=True)
    requested_action: Mapped[str | None] = mapped_column(Text, nullable=True)
    cargo_weight: Mapped[str | None] = mapped_column(String(80), nullable=True)
    commodity: Mapped[str | None] = mapped_column(String(120), nullable=True)

    missing_information: Mapped[str | None] = mapped_column(Text, nullable=True)
    recommended_action: Mapped[str | None] = mapped_column(Text, nullable=True)
    auto_reply: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=utc_now, index=True)
    updated_at: Mapped[datetime | None] = mapped_column(DateTime, default=utc_now, onupdate=utc_now)
