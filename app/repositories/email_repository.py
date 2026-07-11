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
    def get_all(db: Session):
        return db.query(Email).order_by(Email.id.desc()).all()