from sqlalchemy.orm import Session

from app.models.email import Email
from app.repositories.email_repository import EmailRepository
from app.schemas.email import EmailCreate
from app.services.action_recommender import ActionRecommender
from app.services.auto_reply import generate_auto_reply
from app.services.classifier import EmailClassifier
from app.services.duplicate_detector import DuplicateDetector
from app.services.extractor import EmailExtractor
from app.services.missing_info import MissingInfoDetector
from app.services.priority import PriorityEngine
from app.services.sentiment import SentimentAnalyzer
from app.services.thread_detector import EmailThreadDetector


class EmailService:
    @staticmethod
    def create_email(db: Session, data: EmailCreate) -> Email:
        duplicate = DuplicateDetector.find_duplicate(
            db=db,
            customer_name=data.customer_name,
            subject=data.subject,
            body=data.email_body,
        )
        if duplicate:
            # Preserve duplicate protection, but fill an omitted customer name
            # when the user supplies it during a later upload.
            clean_customer = (data.customer_name or "").strip()
            if clean_customer and not duplicate.customer_name:
                duplicate.customer_name = clean_customer
                db.commit()
                db.refresh(duplicate)
            return duplicate

        full_text = f"{data.subject}\n{data.email_body}"
        classification = EmailClassifier.classify(full_text)
        extracted = EmailExtractor.extract(full_text)
        sentiment = SentimentAnalyzer.analyze(full_text)
        priority = PriorityEngine.determine(
            full_text,
            classification.category,
            extracted.get("deadline"),
        )
        missing = MissingInfoDetector.detect(
            classification.category,
            extracted,
            data.customer_name,
        )
        recommended_action = ActionRecommender.recommend(
            classification.category,
            priority.level,
            missing,
        )
        auto_reply = generate_auto_reply(
            data.customer_name,
            classification.category,
            extracted,
            missing,
            recommended_action,
        )

        extracted_count = sum(bool(value) for value in extracted.values())
        extraction_bonus = min(extracted_count / 8, 1.0)
        confidence = min(0.99, (classification.confidence * 0.82) + (extraction_bonus * 0.18))

        email = Email(
            customer_name=data.customer_name,
            subject=data.subject,
            email_body=data.email_body,
            category=classification.category,
            priority=priority.level,
            priority_reason=priority.reason,
            sentiment=sentiment,
            confidence_score=round(confidence, 2),
            status="New",
            thread_id=EmailThreadDetector.generate(data.subject, data.email_body),
            missing_information=", ".join(missing) if missing else None,
            recommended_action=recommended_action,
            auto_reply=auto_reply,
            **extracted,
        )
        return EmailRepository.create(db, email)
