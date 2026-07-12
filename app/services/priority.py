import re
from dataclasses import dataclass


@dataclass(frozen=True)
class PriorityResult:
    level: str
    score: int
    reason: str


class PriorityEngine:
    """Assign priority using operational risk, urgency and deadline rules."""

    CRITICAL_PATTERNS = {
        "cargo is on customs hold": re.compile(
            r"\b(?:customs hold|held by customs|cargo held)\b", re.IGNORECASE
        ),
        "demurrage or detention charges may apply": re.compile(
            r"\b(?:demurrage|detention charges?)\b", re.IGNORECASE
        ),
        "an immediate cargo release is requested": re.compile(
            r"\b(?:release.{0,20}immediately|immediate cargo release|cargo release.{0,20}today)\b",
            re.IGNORECASE,
        ),
        "the shipment may miss a vessel or flight": re.compile(
            r"\b(?:miss(?:ing)? (?:the )?(?:vessel|flight)|flight departs today|vessel sails today)\b",
            re.IGNORECASE,
        ),
        "a safety or temperature-sensitive cargo risk is reported": re.compile(
            r"\b(?:safety risk|hazardous leak|temperature excursion|reefer failure)\b",
            re.IGNORECASE,
        ),
    }
    HIGH_PATTERNS = {
        "the customer marked the request as urgent": re.compile(
            r"\b(?:urgent|asap|immediately|high priority)\b", re.IGNORECASE
        ),
        "a delay or failed delivery is reported": re.compile(
            r"\b(?:delay|delayed|late delivery|not delivered|missing shipment)\b",
            re.IGNORECASE,
        ),
        "cargo damage is reported": re.compile(
            r"\b(?:damaged cargo|cargo damage|broken|leaking)\b", re.IGNORECASE
        ),
        "the customer is escalating a complaint": re.compile(
            r"\b(?:formal complaint|escalate|unacceptable|very disappointed)\b",
            re.IGNORECASE,
        ),
        "customs intervention is required": re.compile(
            r"\b(?:customs|clearance issue|inspection)\b", re.IGNORECASE
        ),
    }
    MEDIUM_PATTERNS = {
        "a booking or capacity response is needed": re.compile(
            r"\b(?:booking|reserve space|space availability)\b", re.IGNORECASE
        ),
        "an invoice or payment review is needed": re.compile(
            r"\b(?:invoice|payment|billing|refund)\b", re.IGNORECASE
        ),
        "a shipment status update is requested": re.compile(
            r"\b(?:tracking|track|status update|eta)\b", re.IGNORECASE
        ),
        "documents require operational review": re.compile(
            r"\b(?:bill of lading|shipping instructions|packing list|documents)\b",
            re.IGNORECASE,
        ),
    }

    @classmethod
    def determine(
        cls,
        text: str,
        category: str,
        deadline: str | None = None,
    ) -> PriorityResult:
        critical_reasons = [
            reason
            for reason, pattern in cls.CRITICAL_PATTERNS.items()
            if pattern.search(text)
        ]
        high_reasons = [
            reason
            for reason, pattern in cls.HIGH_PATTERNS.items()
            if pattern.search(text)
        ]
        medium_reasons = [
            reason
            for reason, pattern in cls.MEDIUM_PATTERNS.items()
            if pattern.search(text)
        ]

        deadline_reasons: list[str] = []
        deadline_text = deadline or ""
        same_day_deadline = bool(
            re.search(
                r"\b(?:today|this morning|this afternoon|this evening)\b",
                deadline_text,
                re.IGNORECASE,
            )
        )
        tomorrow_deadline = bool(
            re.search(r"\btomorrow\b", deadline_text, re.IGNORECASE)
        )
        timed_deadline = bool(
            re.search(r"\b\d{1,2}(?::\d{2})?\s*(?:am|pm)\b", deadline_text, re.IGNORECASE)
        )

        deadline_score = 0
        if same_day_deadline:
            deadline_score = 3
            deadline_reasons.append(f"the stated deadline is {deadline}")
        elif tomorrow_deadline:
            deadline_score = 2
            deadline_reasons.append(f"the response is required by {deadline}")
        elif timed_deadline:
            deadline_score = 2
            deadline_reasons.append(f"a specific deadline of {deadline} was stated")

        score = (
            (4 * len(critical_reasons))
            + (2 * len(high_reasons))
            + len(medium_reasons)
            + deadline_score
        )

        # A near-term deadline alone is High, not Critical. Critical requires
        # serious operational risk plus urgency/deadline, or multiple critical risks.
        is_critical = (
            len(critical_reasons) >= 2
            or (len(critical_reasons) >= 1 and same_day_deadline)
            or (len(critical_reasons) >= 1 and bool(high_reasons) and score >= 8)
            or score >= 11
        )

        if is_critical:
            level = "Critical"
            reasons = critical_reasons + deadline_reasons + high_reasons[:1]
        elif high_reasons or deadline_reasons or score >= 4:
            level = "High"
            reasons = high_reasons + deadline_reasons
        elif medium_reasons or category != "General Enquiry":
            level = "Medium"
            reasons = medium_reasons or [
                f"the email requires action for {category.lower()}"
            ]
        else:
            level = "Low"
            reasons = ["no immediate operational risk or deadline was detected"]

        reason_text = "; ".join(dict.fromkeys(reasons))
        return PriorityResult(
            level=level,
            score=score,
            reason=f"{level} priority because {reason_text}.",
        )
