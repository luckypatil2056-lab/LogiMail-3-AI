import re
from dataclasses import dataclass


@dataclass(frozen=True)
class ClassificationResult:
    category: str
    confidence: float
    matched_terms: tuple[str, ...]


class EmailClassifier:
    RULES: dict[str, dict[str, int]] = {
        "Freight Enquiry": {
            "freight quote": 5, "quotation": 4, "quote": 3, "freight rate": 5,
            "rate request": 5, "shipping cost": 4, "pricing": 3,
        },
        "Booking Request": {
            "booking request": 5, "book cargo": 5, "book shipment": 5,
            "reserve space": 5, "space availability": 4, "schedule shipment": 4,
            "booking": 2,
        },
        "Shipment Tracking": {
            "track": 4, "tracking": 4, "current status": 4, "container status": 5,
            "shipment status": 5, "where is": 3, "eta update": 4, "latest location": 4,
        },
        "Documentation": {
            "bill of lading": 5, "shipping instructions": 5, "packing list": 4,
            "certificate of origin": 5, "document submission": 5, "submit documents": 4,
            "pod request": 5, "proof of delivery": 5, "documentation": 3,
        },
        "Customs Clearance": {
            "customs clearance": 6, "customs": 4, "clearance": 3, "duty": 3,
            "inspection": 3, "customs hold": 6, "bill of entry": 4, "cargo release": 4,
        },
        "Delivery Issue": {
            "delivery delay": 6, "not delivered": 6, "late delivery": 6,
            "shipment delayed": 5, "cargo delayed": 5, "damaged cargo": 5,
            "missing shipment": 6, "delivery issue": 5, "delay": 3, "delayed": 3,
        },
        "Payment or Invoice Issue": {
            "invoice dispute": 7, "incorrect invoice": 6, "wrong invoice": 6,
            "payment issue": 6, "billing issue": 6, "overcharged": 6, "refund": 4,
            "outstanding payment": 4, "invoice amount": 4,
        },
        "Complaint": {
            "formal complaint": 7, "complaint": 5, "poor service": 5,
            "unacceptable": 5, "very disappointed": 5, "escalate": 3,
            "service failure": 5,
        },
    }

    _compiled: dict[str, list[tuple[str, int, re.Pattern[str]]]] = {
        category: [
            (term, weight, re.compile(rf"(?<!\w){re.escape(term)}(?!\w)", re.IGNORECASE))
            for term, weight in terms.items()
        ]
        for category, terms in RULES.items()
    }

    @classmethod
    def classify(cls, text: str) -> ClassificationResult:
        scores: dict[str, int] = {}
        matches: dict[str, list[str]] = {}

        for category, rules in cls._compiled.items():
            category_score = 0
            category_matches: list[str] = []
            for term, weight, pattern in rules:
                if pattern.search(text):
                    category_score += weight
                    category_matches.append(term)
            scores[category] = category_score
            matches[category] = category_matches

        best_category = max(scores, key=scores.get)
        best_score = scores[best_category]
        second_score = sorted(scores.values(), reverse=True)[1]

        if best_score == 0:
            return ClassificationResult("General Enquiry", 0.45, ())

        # Confidence rises with evidence and with separation from the second-best class.
        evidence = min(best_score / 12, 1.0)
        separation = min(max(best_score - second_score, 0) / max(best_score, 1), 1.0)
        confidence = min(0.98, 0.50 + (0.33 * evidence) + (0.15 * separation))

        return ClassificationResult(
            category=best_category,
            confidence=round(confidence, 2),
            matched_terms=tuple(matches[best_category]),
        )
