from app.services.priority import PriorityEngine


def test_customs_demurrage_deadline_is_critical():
    result = PriorityEngine.determine(
        "Cargo is held by customs. Release immediately before 4 PM today. Demurrage may apply.",
        "Customs Clearance",
        "4 PM today",
    )
    assert result.level == "Critical"
    assert "Critical priority" in result.reason


def test_freight_quote_due_tomorrow_is_high_not_critical():
    result = PriorityEngine.determine(
        "Please provide a freight quotation from Mumbai to Dubai by tomorrow afternoon.",
        "Freight Enquiry",
        "tomorrow afternoon",
    )
    assert result.level == "High"
