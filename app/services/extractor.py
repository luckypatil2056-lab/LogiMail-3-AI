import re


class EmailExtractor:
    """Rule-based extraction of common logistics email entities."""

    # References must contain at least one digit. This prevents words such as
    # "request" or "kindly" from being mistaken for shipment references.
    REFERENCE_VALUE = r"(?=[A-Z0-9-]{5,25}\b)(?=[A-Z0-9-]*\d)[A-Z0-9-]{5,25}"

    CONTAINER_RE = re.compile(r"\b[A-Z]{4}[ -]?\d{7}\b", re.IGNORECASE)
    BOOKING_RE = re.compile(
        rf"\b(?:BOOKING(?:\s*(?:NO|NUMBER|#|ID))?|BK)\b\s*[:#-]?\s*({REFERENCE_VALUE})\b",
        re.IGNORECASE,
    )
    BL_RE = re.compile(
        rf"\b(?:BILL OF LADING|B/L|BL)(?:\s*(?:NO|NUMBER|#|ID))?\s*[:#-]?\s*({REFERENCE_VALUE})\b",
        re.IGNORECASE,
    )
    SHIPMENT_RE = re.compile(
        rf"\b(?:SHIPMENT|SHP|TRACKING)(?:\s*(?:NO|NUMBER|#|ID))?\s*[:#-]?\s*({REFERENCE_VALUE})\b",
        re.IGNORECASE,
    )
    INVOICE_RE = re.compile(
        rf"\b(?:INVOICE|INV)(?:\s*(?:NO|NUMBER|#|ID))?\s*[:#-]?\s*({REFERENCE_VALUE})\b",
        re.IGNORECASE,
    )

    WEIGHT_VALUE = r"(\d+(?:[.,]\d+)?)\s*(KG|KGS|KILOGRAMS?|MT|TONNES?|TONS?|LB|LBS)"
    WEIGHT_RE = re.compile(rf"\b{WEIGHT_VALUE}\b", re.IGNORECASE)

    DATE_TEXT = (
        r"(?:today|tomorrow)(?:\s+(?:morning|afternoon|evening))?"
        r"|\d{1,2}(?:st|nd|rd|th)?(?:\s+of)?\s+[A-Za-z]{3,9}(?:\s+\d{2,4})?"
        r"|\d{1,2}[/-]\d{1,2}[/-]\d{2,4}"
        r"|[A-Za-z]{3,9}\s+\d{1,2}(?:,\s*\d{4})?"
    )
    TIME_TEXT = r"\d{1,2}(?::\d{2})?\s*(?:AM|PM)"

    ETA_RE = re.compile(
        rf"\bETA(?:\s*(?:IS|ON))?\s*[:#-]?\s*({DATE_TEXT})",
        re.IGNORECASE,
    )
    SHIPMENT_DATE_RE = re.compile(
        rf"\b(?:EXPECTED\s+SHIPMENT\s+DATE|SHIPMENT\s+DATE|SAILING\s+DATE|ETD|DEPARTURE\s+DATE)"
        rf"(?:\s*(?:IS|ON))?\s*[:#-]?\s*({DATE_TEXT})",
        re.IGNORECASE,
    )
    PLANNED_SHIPMENT_DATE_RE = re.compile(
        rf"\b(?:PLAN|PLANNING|SCHEDULED|INTEND)\s+TO\s+SHIP\s+ON\s+({DATE_TEXT})",
        re.IGNORECASE,
    )
    DEADLINE_RE = re.compile(
        rf"\b(?:DEADLINE(?:\s+IS)?|BEFORE|BY|NO\s+LATER\s+THAN)\s*[:#-]?\s*"
        rf"((?:{TIME_TEXT}\s*)?(?:{DATE_TEXT})(?:\s+(?:AT|BEFORE)?\s*{TIME_TEXT})?"
        rf"|{TIME_TEXT}(?:\s+(?:TODAY|TOMORROW))?)",
        re.IGNORECASE,
    )

    ROUTE_RE = re.compile(
        r"\bfrom\s+([A-Za-z][A-Za-z .'-]{1,50}?)\s+to\s+"
        r"([A-Za-z][A-Za-z .'-]{1,50}?)(?=[,.;\n]|\s+(?:on|by|for|with|via|and)\b|$)",
        re.IGNORECASE,
    )
    ORIGIN_RE = re.compile(
        r"\b(?:origin|pol|port of loading)\s*[:#-]\s*"
        r"([A-Za-z][A-Za-z .'-]{1,50})(?=[,.;\n]|$)",
        re.IGNORECASE,
    )
    DESTINATION_RE = re.compile(
        r"\b(?:destination|pod|port of discharge)\s*[:#-]\s*"
        r"([A-Za-z][A-Za-z .'-]{1,50})(?=[,.;\n]|$)",
        re.IGNORECASE,
    )

    # Require an explicit label separator. This prevents "plan to ship on ..."
    # from being interpreted as a vessel name.
    VESSEL_RE = re.compile(
        r"\b(?:vessel(?:\s+(?:name|no|number))?|ship\s+name)\s*"
        r"(?::|#|-|\bis\b)\s*([A-Za-z0-9][A-Za-z0-9 .'-]{2,60})(?=[,.;\n]|$)",
        re.IGNORECASE,
    )
    FLIGHT_RE = re.compile(
        r"\bflight(?:\s*(?:no|number))?\s*[:#-]?\s*"
        r"([A-Z]{2,3}[-\s]?\d{2,4})\b",
        re.IGNORECASE,
    )

    COMMODITY_RE = re.compile(
        r"\b(?:commodity|cargo|goods)\s*[:#-]\s*"
        r"([A-Za-z0-9][A-Za-z0-9 /&'-]{2,80})(?=[,.;\n]|$)",
        re.IGNORECASE,
    )
    WEIGHT_COMMODITY_RE = re.compile(
        rf"\b{WEIGHT_VALUE}\s+(?:of\s+)?"
        r"([A-Za-z][A-Za-z0-9 /&'-]{2,80}?)(?=\s+from\b|[,.;\n]|$)",
        re.IGNORECASE,
    )

    ACTION_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
        (
            "Provide a freight quotation",
            re.compile(r"\b(?:send|provide|share).{0,25}(?:quote|quotation|rate)", re.IGNORECASE),
        ),
        (
            "Create or confirm the shipment booking",
            re.compile(r"\b(?:book|booking|reserve space|confirm booking)\b", re.IGNORECASE),
        ),
        (
            "Provide the latest shipment status",
            re.compile(r"\b(?:track|tracking|status update|current status|latest location)\b", re.IGNORECASE),
        ),
        (
            "Release the cargo",
            re.compile(r"\b(?:release cargo|cargo release|release the shipment)\b", re.IGNORECASE),
        ),
        (
            "Complete customs clearance",
            re.compile(r"\b(?:clear customs|customs clearance|complete clearance)\b", re.IGNORECASE),
        ),
        (
            "Correct or review the invoice",
            re.compile(r"\b(?:correct|review|revise|dispute).{0,25}invoice\b", re.IGNORECASE),
        ),
        (
            "Provide proof of delivery",
            re.compile(r"\b(?:pod|proof of delivery)\b", re.IGNORECASE),
        ),
        (
            "Resolve the delivery issue",
            re.compile(r"\b(?:resolve|investigate|explain).{0,30}(?:delay|delivery|damage|missing)\b", re.IGNORECASE),
        ),
        (
            "Review the submitted documents",
            re.compile(
                r"\b(?:review|check|verify).{0,25}"
                r"(?:documents|shipping instructions|packing list|bill of lading)\b",
                re.IGNORECASE,
            ),
        ),
    )

    @staticmethod
    def _clean(value: str | None) -> str | None:
        if not value:
            return None
        return re.sub(r"\s+", " ", value).strip(" ,.;:-") or None

    @classmethod
    def extract(cls, text: str) -> dict[str, str | None]:
        result: dict[str, str | None] = {
            "shipment_number": None,
            "container_number": None,
            "booking_number": None,
            "bill_of_lading": None,
            "invoice_number": None,
            "origin": None,
            "destination": None,
            "vessel_or_flight": None,
            "shipment_date": None,
            "eta": None,
            "deadline": None,
            "requested_action": None,
            "cargo_weight": None,
            "commodity": None,
        }

        match = cls.CONTAINER_RE.search(text)
        if match:
            result["container_number"] = (
                match.group(0).replace(" ", "").replace("-", "").upper()
            )

        for key, pattern in (
            ("booking_number", cls.BOOKING_RE),
            ("bill_of_lading", cls.BL_RE),
            ("shipment_number", cls.SHIPMENT_RE),
            ("invoice_number", cls.INVOICE_RE),
        ):
            match = pattern.search(text)
            if match:
                result[key] = match.group(1).upper()

        route = cls.ROUTE_RE.search(text)
        if route:
            result["origin"] = cls._clean(route.group(1))
            result["destination"] = cls._clean(route.group(2))
        else:
            origin = cls.ORIGIN_RE.search(text)
            destination = cls.DESTINATION_RE.search(text)
            if origin:
                result["origin"] = cls._clean(origin.group(1))
            if destination:
                result["destination"] = cls._clean(destination.group(1))

        vessel = cls.VESSEL_RE.search(text)
        flight = cls.FLIGHT_RE.search(text)
        if vessel:
            result["vessel_or_flight"] = cls._clean(vessel.group(1))
        elif flight:
            result["vessel_or_flight"] = cls._clean(flight.group(1).upper())

        shipment_date = cls.SHIPMENT_DATE_RE.search(text)
        if not shipment_date:
            shipment_date = cls.PLANNED_SHIPMENT_DATE_RE.search(text)
        eta = cls.ETA_RE.search(text)
        deadline = cls.DEADLINE_RE.search(text)
        if shipment_date:
            result["shipment_date"] = cls._clean(shipment_date.group(1))
        if eta:
            result["eta"] = cls._clean(eta.group(1))
        if deadline:
            result["deadline"] = cls._clean(deadline.group(1))

        weight = cls.WEIGHT_RE.search(text)
        if weight:
            result["cargo_weight"] = f"{weight.group(1)} {weight.group(2).upper()}"

        commodity = cls.COMMODITY_RE.search(text)
        if commodity:
            result["commodity"] = cls._clean(commodity.group(1))
        else:
            weight_commodity = cls.WEIGHT_COMMODITY_RE.search(text)
            if weight_commodity:
                result["commodity"] = cls._clean(weight_commodity.group(3))

        for action, pattern in cls.ACTION_PATTERNS:
            if pattern.search(text):
                result["requested_action"] = action
                break

        return result
