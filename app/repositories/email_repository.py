from datetime import date, datetime, time, timedelta

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.email import Email


class EmailRepository:
    @staticmethod
    def create(db: Session, email: Email) -> Email:
        db.add(email)
        db.commit()
        db.refresh(email)
        return email

    @staticmethod
    def get_by_id(db: Session, email_id: int) -> Email | None:
        return db.query(Email).filter(Email.id == email_id).first()

    @staticmethod
    def get_all(db: Session, limit: int | None = None) -> list[Email]:
        query = db.query(Email).order_by(Email.created_at.desc(), Email.id.desc())
        if limit:
            query = query.limit(limit)
        return query.all()

    @staticmethod
    def search(
        db: Session,
        *,
        q: str = "",
        category: str | None = None,
        priority: str | None = None,
        sentiment: str | None = None,
        status: str | None = None,
        date_from: date | None = None,
        date_to: date | None = None,
    ) -> list[Email]:
        query = db.query(Email)

        if q.strip():
            keyword = f"%{q.strip()}%"
            query = query.filter(
                or_(
                    Email.customer_name.ilike(keyword),
                    Email.subject.ilike(keyword),
                    Email.email_body.ilike(keyword),
                    Email.category.ilike(keyword),
                    Email.shipment_number.ilike(keyword),
                    Email.container_number.ilike(keyword),
                    Email.booking_number.ilike(keyword),
                    Email.bill_of_lading.ilike(keyword),
                    Email.invoice_number.ilike(keyword),
                    Email.origin.ilike(keyword),
                    Email.destination.ilike(keyword),
                )
            )

        if category:
            query = query.filter(Email.category == category)
        if priority:
            query = query.filter(Email.priority == priority)
        if sentiment:
            query = query.filter(Email.sentiment == sentiment)
        if status:
            query = query.filter(Email.status == status)
        if date_from:
            query = query.filter(Email.created_at >= datetime.combine(date_from, time.min))
        if date_to:
            query = query.filter(Email.created_at < datetime.combine(date_to + timedelta(days=1), time.min))

        return query.order_by(Email.created_at.desc(), Email.id.desc()).all()

    @staticmethod
    def delete(db: Session, email: Email) -> None:
        db.delete(email)
        db.commit()
