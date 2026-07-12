from sqlalchemy import inspect, text
from sqlalchemy.engine import Engine

from app.core.logger import logger
from app.database.base import Base


# Lightweight SQLite migration support for this assignment project.
# It preserves the user's existing database while adding newly introduced columns.
SQLITE_COLUMNS: dict[str, str] = {
    "priority_reason": "TEXT",
    "thread_id": "VARCHAR(100)",
    "shipment_number": "VARCHAR(50)",
    "invoice_number": "VARCHAR(50)",
    "origin": "VARCHAR(120)",
    "destination": "VARCHAR(120)",
    "vessel_or_flight": "VARCHAR(120)",
    "shipment_date": "VARCHAR(80)",
    "deadline": "VARCHAR(120)",
    "requested_action": "TEXT",
    "cargo_weight": "VARCHAR(80)",
    "commodity": "VARCHAR(120)",
    "missing_information": "TEXT",
    "recommended_action": "TEXT",
    "updated_at": "DATETIME",
}


def initialize_database(engine: Engine) -> None:
    Base.metadata.create_all(bind=engine)

    if engine.dialect.name != "sqlite":
        return

    inspector = inspect(engine)
    if "emails" not in inspector.get_table_names():
        return

    existing = {column["name"] for column in inspector.get_columns("emails")}

    with engine.begin() as connection:
        for name, sql_type in SQLITE_COLUMNS.items():
            if name not in existing:
                logger.info("Adding database column emails.%s", name)
                connection.execute(text(f"ALTER TABLE emails ADD COLUMN {name} {sql_type}"))

        # Normalize legacy enum names created by SQLAlchemy Enum.
        connection.execute(text("UPDATE emails SET status = 'New' WHERE status = 'NEW'"))
        connection.execute(text("UPDATE emails SET status = 'Under Review' WHERE status = 'UNDER_REVIEW'"))
        connection.execute(text("UPDATE emails SET status = 'Action Taken' WHERE status = 'ACTION_TAKEN'"))
        connection.execute(text("UPDATE emails SET status = 'Closed' WHERE status = 'CLOSED'"))

        # Keep useful values from the earlier schema.
        if "missing_fields" in existing:
            connection.execute(
                text(
                    "UPDATE emails SET missing_information = missing_fields "
                    "WHERE (missing_information IS NULL OR missing_information = '') "
                    "AND missing_fields IS NOT NULL"
                )
            )
        if "port" in existing:
            connection.execute(
                text(
                    "UPDATE emails SET destination = port "
                    "WHERE (destination IS NULL OR destination = '') AND port IS NOT NULL"
                )
            )
        connection.execute(
            text(
                "UPDATE emails SET updated_at = created_at "
                "WHERE updated_at IS NULL AND created_at IS NOT NULL"
            )
        )
        connection.execute(text("CREATE INDEX IF NOT EXISTS ix_emails_thread_id ON emails (thread_id)"))
