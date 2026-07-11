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
from app.services.missing_info import MissingInfoDetector
from app.services.thread_detector import EmailThreadDetector
from app.services.duplicate_detector import DuplicateDetector


class EmailService:

    @staticmethod
    def create_email(db: Session, data: EmailCreate) -> Email:
        """
        Complete AI Email Processing Pipeline

        Steps
        -----
        1. Duplicate Detection
        2. Thread Detection
        3. Classification
        4. Entity Extraction
        5. Missing Information Detection
        6. Validation
        7. Sentiment Analysis
        8. Priority Detection
        9. Auto Reply Generation
        10. Save Email
        """

        # -------------------------------
        # Duplicate Detection
        # -------------------------------

        duplicate = DuplicateDetector.find_duplicate(
            db=db,
            customer_name=data.customer_name,
            subject=data.subject,
            body=data.email_body,
        )

        # Return existing email if duplicate found
        if duplicate:
            return duplicate

        # -------------------------------
        # Combine text
        # -------------------------------

        text = f"{data.subject} {data.email_body}"

        # -------------------------------
        # Thread Detection
        # -------------------------------

        thread_id = EmailThreadDetector.generate(
            data.subject,
            data.email_body,
        )

        # -------------------------------
        # Classification
        # -------------------------------

        category, confidence = EmailClassifier.classify(text)

        # -------------------------------
        # Information Extraction
        # -------------------------------

        details = EmailExtractor.extract(data.email_body)

        # -------------------------------
        # Missing Information
        # -------------------------------

        missing_information = MissingInfoDetector.detect(
            category,
            text,
        )

        # -------------------------------
        # Generic Validation
        # -------------------------------

        missing_fields = EmailValidator.find_missing(details)

        # -------------------------------
        # Sentiment
        # -------------------------------

        sentiment = SentimentAnalyzer.analyze(text)

        # -------------------------------
        # Priority
        # -------------------------------

        priority = PriorityEngine.determine(text)

        # -------------------------------
        # Auto Reply
        # -------------------------------

        auto_reply = generate_auto_reply(
            customer_name=data.customer_name,
            category=category,
            extracted=details,
            missing_fields=missing_fields,
        )

        # -------------------------------
        # Create Email Object
        # -------------------------------

        email = Email(
            customer_name=data.customer_name,
            subject=data.subject,
            email_body=data.email_body,

            category=category,
            confidence_score=confidence,
            sentiment=sentiment,
            priority=priority,

            thread_id=thread_id,

            container_number=details.get("container_number"),
            booking_number=details.get("booking_number"),
            bill_of_lading=details.get("bill_of_lading"),
            port=details.get("port"),
            eta=details.get("eta"),

            missing_fields=", ".join(missing_fields)
            if missing_fields else "None",

            missing_information=", ".join(missing_information)
            if missing_information else "None",

            auto_reply=auto_reply,
        )

        return EmailRepository.create(db, email)