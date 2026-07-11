class PriorityEngine:

    HIGH = [
        "delay",
        "urgent",
        "complaint",
        "customs",
        "damaged",
        "missing"
    ]

    MEDIUM = [
        "booking",
        "invoice",
        "payment",
        "schedule",
        "eta"
    ]

    @classmethod
    def determine(cls, text: str) -> str:

        text = text.lower()

        if any(word in text for word in cls.HIGH):
            return "High"

        if any(word in text for word in cls.MEDIUM):
            return "Medium"

        return "Low"
    