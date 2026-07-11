import re


class EmailClassifier:

    RULES = {
        "Shipment Delay": [
            "delay",
            "delayed",
            "late",
            "postponed",
            "running behind",
        ],

        "Booking Request": [
            "booking",
            "book vessel",
            "reserve",
            "schedule shipment",
        ],

        "Customs Clearance": [
            "customs",
            "clearance",
            "duty",
            "inspection",
        ],

        "Documentation": [
            "bill of lading",
            "bl",
            "invoice",
            "packing list",
            "certificate",
        ],

        "Delivery Issue": [
            "delivery",
            "dispatch",
            "not delivered",
            "missing shipment",
        ],

        "Billing": [
            "payment",
            "invoice",
            "billing",
            "refund",
        ],

        "Customer Complaint": [
            "complaint",
            "poor service",
            "unhappy",
            "issue",
        ]
    }

    @classmethod
    def classify(cls, text: str):

        text = text.lower()

        best_category = "General Inquiry"
        highest_score = 0

        for category, keywords in cls.RULES.items():

            score = 0

            for keyword in keywords:

                if re.search(rf"\b{re.escape(keyword)}\b", text):
                    score += 1

            if score > highest_score:
                highest_score = score
                best_category = category

        confidence = min(1.0, highest_score * 0.3)

        return best_category, round(confidence, 2)