from app.services.classifier import EmailClassifier


def test_freight_enquiry_classification():
    result = EmailClassifier.classify("Please provide a freight quotation from Mumbai to Dubai")
    assert result.category == "Freight Enquiry"
    assert result.confidence >= 0.5


def test_invoice_dispute_classification():
    result = EmailClassifier.classify("We dispute the incorrect invoice INV-100")
    assert result.category == "Payment or Invoice Issue"
