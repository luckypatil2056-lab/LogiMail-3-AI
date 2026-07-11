from collections import Counter
from sqlalchemy.orm import Session

from app.models.email import Email


class AnalyticsService:

    @staticmethod
    def dashboard_summary(db: Session) -> dict:

        emails = db.query(Email).all()

        categories = Counter()
        priorities = Counter()
        sentiments = Counter()
        statuses = Counter()

        confidence_total = 0.0

        for email in emails:

            categories[email.category or "Unknown"] += 1
            priorities[email.priority or "Unknown"] += 1
            sentiments[email.sentiment or "Unknown"] += 1
            statuses[str(email.status)] += 1

            confidence_total += email.confidence_score or 0

        total = len(emails)

        average_confidence = (
            round((confidence_total / total) * 100, 2)
            if total
            else 0
        )

        return {
            "total_emails": total,
            "categories": dict(categories),
            "priorities": dict(priorities),
            "sentiments": dict(sentiments),
            "statuses": dict(statuses),
            "average_confidence": average_confidence,
        }
    