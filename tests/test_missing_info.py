from app.services.missing_info import MissingInfoDetector


def test_booking_missing_fields_are_category_aware():
    extracted = {
        "shipment_number": None, "container_number": None, "booking_number": "BK12345",
        "bill_of_lading": None, "origin": "Mumbai", "destination": "Dubai",
        "shipment_date": None, "cargo_weight": None, "commodity": None,
        "requested_action": "Create or confirm the shipment booking", "invoice_number": None,
    }
    missing = MissingInfoDetector.detect("Booking Request", extracted, "Test Customer")
    assert "Expected shipment date" in missing
    assert "Cargo weight" in missing
    assert "Commodity" in missing
