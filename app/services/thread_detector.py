import hashlib
import re


class EmailThreadDetector:
    """
    Generates a thread ID for related logistics emails.
    Emails with the same shipment/order reference
    will belong to the same thread.
    """

    @staticmethod
    def generate(subject: str, body: str) -> str:

        text = f"{subject} {body}"

        # Container Number
        match = re.search(
            r"\b[A-Z]{4}\d{7}\b",
            text,
            re.IGNORECASE
        )
        if match:
            return f"CONT-{match.group().upper()}"

        # Booking Number
        match = re.search(
            r"\bBK\d+\b",
            text,
            re.IGNORECASE
        )
        if match:
            return f"BOOK-{match.group().upper()}"

        # Bill Of Lading
        match = re.search(
            r"\bBL\d+\b",
            text,
            re.IGNORECASE
        )
        if match:
            return f"BL-{match.group().upper()}"

        # Order ID
        match = re.search(
            r"\bORD\d+\b",
            text,
            re.IGNORECASE
        )
        if match:
            return f"ORD-{match.group().upper()}"

        # Tracking Number
        match = re.search(
            r"\bTRK\d+\b",
            text,
            re.IGNORECASE
        )
        if match:
            return f"TRK-{match.group().upper()}"

        # Fallback based on subject
        normalized = re.sub(
            r"^(re:|fw:|fwd:)\s*",
            "",
            subject.strip(),
            flags=re.IGNORECASE
        )

        return hashlib.md5(
            normalized.lower().encode()
        ).hexdigest()[:12]