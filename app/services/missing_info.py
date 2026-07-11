import re


class MissingInfoDetector:

    CATEGORY_FIELDS = {
        "Shipment Delay": [
            ("Tracking Number", r"\b[A-Z0-9]{8,}\b"),
            ("Expected Delivery Date", r"\d{1,2}[/-]\d{1,2}[/-]\d{2,4}"),
            ("Delay Reason", r"(traffic|weather|customs|strike|delay)")
        ],

        "Order Status": [
            ("Order ID", r"\bORD\d+\b"),
            ("Customer Name", r"[A-Z][a-z]+\s[A-Z][a-z]+")
        ],

        "Payment Issue": [
            ("Invoice Number", r"\bINV\d+\b"),
            ("Purchase Order", r"\bPO\d+\b"),
            ("Amount", r"\$\d+|\d+\s?USD|\d+\s?INR")
        ],

        "Complaint": [
            ("Order ID", r"\bORD\d+\b"),
            ("Damage Description", r"(damaged|broken|missing|crack)"),
            ("Photo Mention", r"(attached|photo|image|picture)")
        ],

        "General Inquiry": [
            ("Customer Name", r"[A-Z][a-z]+\s[A-Z][a-z]+")
        ]
    }

    @classmethod
    def detect(cls, category: str, text: str):

        missing = []

        fields = cls.CATEGORY_FIELDS.get(category, [])

        for field, pattern in fields:

            if not re.search(pattern, text, re.I):
                missing.append(field)

        return missing
    