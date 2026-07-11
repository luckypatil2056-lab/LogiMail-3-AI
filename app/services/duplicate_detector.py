from difflib import SequenceMatcher

from sqlalchemy.orm import Session

from app.models.email import Email


class DuplicateDetector:
    """
    Detects duplicate or highly similar emails.
    """

    SIMILARITY_THRESHOLD = 0.90

    @staticmethod
    def _similarity(a: str, b: str) -> float:
        return SequenceMatcher(
            None,
            a.lower(),
            b.lower()
        ).ratio()

    @classmethod
    def find_duplicate(
        cls,
        db: Session,
        customer_name: str | None,
        subject: str,
        body: str,
    ) -> Email | None:

        emails = db.query(Email).all()

        for email in emails:

            if customer_name and email.customer_name:
                if customer_name.lower() != email.customer_name.lower():
                    continue

            subject_score = cls._similarity(
                subject,
                email.subject or ""
            )

            body_score = cls._similarity(
                body,
                email.email_body or ""
            )

            if (
                subject_score >= cls.SIMILARITY_THRESHOLD
                and body_score >= cls.SIMILARITY_THRESHOLD
            ):
                return email

        return None