from app.services.extractor import EmailExtractor


def test_extracts_core_shipment_fields():
    result = EmailExtractor.extract(
        "Container MSCU1234567 from Mumbai to Rotterdam. "
        "Commodity: cotton garments. Weight 8500 KG. ETA: 19 July 2026."
    )
    assert result["container_number"] == "MSCU1234567"
    assert result["origin"] == "Mumbai"
    assert result["destination"] == "Rotterdam"
    assert result["cargo_weight"] == "8500 KG"
    assert result["commodity"] == "cotton garments"


def test_extracts_commodity_after_weight():
    result = EmailExtractor.extract(
        "Please provide a freight quotation for 2,500 kg of electronic equipment "
        "from Mumbai to Dubai. Expected shipment date is 20 July 2026. "
        "Please send the quotation by tomorrow afternoon."
    )
    assert result["cargo_weight"] == "2,500 KG"
    assert result["commodity"] == "electronic equipment"
    assert result["origin"] == "Mumbai"
    assert result["destination"] == "Dubai"
    assert result["shipment_date"] == "20 July 2026"
    assert result["deadline"] == "tomorrow afternoon"


def test_does_not_extract_words_as_references_or_vessel():
    result = EmailExtractor.extract(
        "Rate request for Dubai shipment\n"
        "Kindly share your best freight rate from Nhava Sheva to Dubai. "
        "Cargo: industrial pumps. Weight 12 MT. We plan to ship on 22 July 2026."
    )
    assert result["shipment_number"] is None
    assert result["vessel_or_flight"] is None
    assert result["destination"] == "Dubai"
    assert result["shipment_date"] == "22 July 2026"
