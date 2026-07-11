from app.database.database import Base

# Import all models here so SQLAlchemy registers them
from app.models.email import Email

__all__ = ["Base", "Email"]