from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.email import Email


class DuplicateDetector:
    @staticmethod
    def find_duplicate(
        db: Session,
        customer_name: str | None,
        subject: str,
        body: str,
    ) -> Email | None:
        query = db.query(Email).filter(
            func.lower(Email.subject) == subject.strip().lower(),
            func.lower(Email.email_body) == body.strip().lower(),
        )
        if customer_name:
            query = query.filter(func.lower(Email.customer_name) == customer_name.strip().lower())
        else:
            query = query.filter(Email.customer_name.is_(None))
        return query.first()
