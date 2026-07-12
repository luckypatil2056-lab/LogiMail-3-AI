import hashlib
import re


class EmailThreadDetector:
    REFERENCE_PATTERNS = (
        ("CONT", re.compile(r"\b[A-Z]{4}[ -]?\d{7}\b", re.IGNORECASE)),
        ("BOOK", re.compile(r"\b(?:BK[-\s]?[A-Z0-9]{5,}|BOOKING(?:\s*(?:NO|NUMBER|#))?[:\s-]*[A-Z0-9-]{5,})\b", re.IGNORECASE)),
        ("BL", re.compile(r"\b(?:BL[-\s]?[A-Z0-9]{5,}|B/L[:\s-]*[A-Z0-9-]{5,})\b", re.IGNORECASE)),
        ("SHIP", re.compile(r"\b(?:SHP|SHIP|TRK)[-\s]?[A-Z0-9]{5,}\b", re.IGNORECASE)),
    )

    @classmethod
    def generate(cls, subject: str, body: str) -> str:
        text = f"{subject} {body}"
        for prefix, pattern in cls.REFERENCE_PATTERNS:
            match = pattern.search(text)
            if match:
                normalized = re.sub(r"[^A-Z0-9]", "", match.group(0).upper())
                return f"{prefix}-{normalized}"

        normalized_subject = re.sub(r"^(?:re|fw|fwd):\s*", "", subject.strip(), flags=re.IGNORECASE)
        normalized_subject = re.sub(r"\s+", " ", normalized_subject.lower())
        return "SUBJ-" + hashlib.sha256(normalized_subject.encode("utf-8")).hexdigest()[:12]
