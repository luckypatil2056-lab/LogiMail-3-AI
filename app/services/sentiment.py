import re


class SentimentAnalyzer:
    ANGRY = (
        re.compile(r"\b(?:furious|angry|outrageous|unacceptable|disgraceful|legal action)\b", re.IGNORECASE),
        re.compile(r"\b(?:worst service|completely unacceptable|extremely disappointed)\b", re.IGNORECASE),
    )
    FRUSTRATED = (
        re.compile(r"\b(?:frustrated|disappointed|poor service|repeatedly|still waiting|no response)\b", re.IGNORECASE),
        re.compile(r"\b(?:delay|delayed|problem|issue|not delivered|incorrect)\b", re.IGNORECASE),
    )
    URGENT = (
        re.compile(r"\b(?:urgent|asap|immediately|critical|time-sensitive|before close of business)\b", re.IGNORECASE),
        re.compile(r"\b(?:today|within one hour|before \d{1,2}(?::\d{2})?\s*(?:am|pm))\b", re.IGNORECASE),
    )
    POSITIVE = (
        re.compile(r"\b(?:thank you|thanks|appreciate|excellent|great service|pleased|happy)\b", re.IGNORECASE),
    )

    @classmethod
    def analyze(cls, text: str) -> str:
        angry = sum(bool(pattern.search(text)) for pattern in cls.ANGRY)
        frustrated = sum(bool(pattern.search(text)) for pattern in cls.FRUSTRATED)
        urgent = sum(bool(pattern.search(text)) for pattern in cls.URGENT)
        positive = sum(bool(pattern.search(text)) for pattern in cls.POSITIVE)

        if angry:
            return "Angry"
        if urgent and urgent >= frustrated:
            return "Urgent"
        if frustrated:
            return "Frustrated"
        if positive:
            return "Positive"
        return "Neutral"
