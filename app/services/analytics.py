from collections import Counter

from sqlalchemy.orm import Session

from app.models.email import Email


class AnalyticsService:
    @staticmethod
    def dashboard_summary(db: Session) -> dict:
        emails = db.query(Email).order_by(Email.created_at.desc(), Email.id.desc()).all()
        total = len(emails)

        categories = Counter(email.category or "Unknown" for email in emails)
        priorities = Counter(email.priority or "Unknown" for email in emails)
        sentiments = Counter(email.sentiment or "Unknown" for email in emails)
        statuses = Counter(email.status or "Unknown" for email in emails)

        average_confidence = round(
            (sum(email.confidence_score or 0 for email in emails) / total) * 100,
            2,
        ) if total else 0.0

        return {
            "total_emails": total,
            "critical_high": sum(email.priority in {"Critical", "High"} for email in emails),
            "complaints": sum(email.category == "Complaint" for email in emails),
            "awaiting_action": sum(email.status in {"New", "Under Review"} for email in emails),
            "missing_information": sum(bool(email.missing_information and email.missing_information != "None") for email in emails),
            "average_confidence": average_confidence,
            "category_distribution": dict(categories),
            "priority_distribution": dict(priorities),
            "sentiment_distribution": dict(sentiments),
            "status_distribution": dict(statuses),
            "recent_emails": [
                {
                    "id": email.id,
                    "customer_name": email.customer_name,
                    "subject": email.subject,
                    "category": email.category,
                    "priority": email.priority,
                    "status": email.status,
                    "created_at": email.created_at.isoformat() if email.created_at else None,
                }
                for email in emails[:8]
            ],
        }
