from datetime import datetime
from enum import Enum

from sqlalchemy import DateTime, Enum as SqlEnum, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database.database import Base


class EmailStatus(str, Enum):
    NEW = "New"
    UNDER_REVIEW = "Under Review"
    ACTION_TAKEN = "Action Taken"
    CLOSED = "Closed"


class Email(Base):

    __tablename__ = "emails"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    customer_name: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    subject: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    email_body: Mapped[str] = mapped_column(
        Text
    )

    category: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    priority: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    sentiment: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    confidence_score: Mapped[float] = mapped_column(
        Float,
        default=0.0
    )

    status: Mapped[EmailStatus] = mapped_column(
        SqlEnum(EmailStatus),
        default=EmailStatus.NEW
    )

    # Thread Detection
    thread_id: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
        index=True
    )

    container_number: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    booking_number: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True
    )

    bill_of_lading: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True
    )

    port: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    eta: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True
    )

    # Generic validator output
    missing_fields: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Category-aware missing information
    missing_information: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # AI generated reply
    auto_reply: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )