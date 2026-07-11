class SentimentAnalyzer:

    POSITIVE = [
        "thanks",
        "thank you",
        "appreciate",
        "resolved",
        "received",
        "great",
        "excellent",
        "good"
    ]

    NEGATIVE = [
        "delay",
        "delayed",
        "late",
        "complaint",
        "issue",
        "problem",
        "damaged",
        "missing",
        "urgent",
        "angry",
        "frustrated"
    ]

    @classmethod
    def analyze(cls, text: str) -> str:

        text = text.lower()

        positive = sum(word in text for word in cls.POSITIVE)
        negative = sum(word in text for word in cls.NEGATIVE)

        if negative > positive:
            return "Negative"

        if positive > negative:
            return "Positive"

        return "Neutral"