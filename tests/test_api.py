from pathlib import Path

from fastapi.testclient import TestClient

from app.database.database import engine
from app.database.migrations import initialize_database
from app.main import app


def test_root_redirect_and_create_email():
    initialize_database(engine)
    with TestClient(app) as client:
        response = client.get("/", follow_redirects=False)
        assert response.status_code == 307
        response = client.post(
            "/emails",
            json={
                "customer_name": "API Test Customer",
                "subject": "Track container APIU1234567",
                "email_body": "Please provide the latest container status for APIU1234567.",
            },
        )
        assert response.status_code in {200, 201}
        assert response.json()["category"] == "Shipment Tracking"
