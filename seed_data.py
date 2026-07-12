import json
from pathlib import Path

from app.core.config import BASE_DIR
from app.database.database import SessionLocal, engine
from app.database.migrations import initialize_database
from app.schemas.email import EmailCreate
from app.services.email_service import EmailService


def main() -> None:
    initialize_database(engine)
    path = BASE_DIR / "sample_data" / "emails.json"
    samples = json.loads(path.read_text(encoding="utf-8"))
    created_or_found = 0
    with SessionLocal() as db:
        for item in samples:
            EmailService.create_email(db, EmailCreate(**item))
            created_or_found += 1
    print(f"Processed {created_or_found} sample emails.")


if __name__ == "__main__":
    main()
