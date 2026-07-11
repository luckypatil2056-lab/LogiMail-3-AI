from sqlalchemy.orm import Session

from app.models.email import Email
from app.repositories.email_repository import EmailRepository
from app.schemas.email import EmailCreate

from app.services.classifier import EmailClassifier
from app.services.extractor import EmailExtractor
from app.services.sentiment import SentimentAnalyzer
from app.services.priority import PriorityEngine
from app.services.validator import EmailValidator
from app.services.auto_reply import generate_auto_reply


class EmailService:

    @staticmethod
    def create_email(db: Session, data: EmailCreate):

        text = f"{data.subject} {data.email_body}"

        # Classification
        category, confidence = EmailClassifier.classify(text)

        # Information Extraction
        details = EmailExtractor.extract(data.email_body)

        # Missing Information Detection
        missing_fields = EmailValidator.find_missing(details)

        if isinstance(missing_fields, str):

            missing_fields = [
              missing_fields
    ]

        # Convert string to list
        # Example:
        # "Booking Number, Bill of Lading, ETA"
        # becomes:
        # ["Booking Number", "Bill of Lading", "ETA"]

        if isinstance(missing_fields, str):
            missing_fields = [
                field.strip()
                for field in missing_fields.split(",")
            ]

        # Sentiment Analysis
        sentiment = SentimentAnalyzer.analyze(text)

        # Priority Detection
        priority = PriorityEngine.determine(text)

        # Auto Reply Generation
        auto_reply = generate_auto_reply(
            customer_name=data.customer_name,
            category=category,
            extracted=details,
            missing_fields=missing_fields
        )

        email = Email(
            subject=data.subject,
            email_body=data.email_body,
            customer_name=data.customer_name,

            category=category,
            confidence_score=confidence,
            sentiment=sentiment,
            priority=priority,

            container_number=details["container_number"],
            booking_number=details["booking_number"],
            bill_of_lading=details["bill_of_lading"],
            port=details["port"],
            eta=details["eta"],

            missing_fields=", ".join(missing_fields),

            auto_reply=auto_reply
        )

        return EmailRepository.create(db, email)