import re


class EmailExtractor:

    @staticmethod
    def extract(text: str) -> dict[str, str | None]:

        result: dict[str, str | None] = {
            "container_number": None,
            "booking_number": None,
            "bill_of_lading": None,
            "port": None,
            "eta": None,
        }

        # Container Number (e.g. ABCD1234567)
        container = re.search(r"\b[A-Z]{4}\d{7}\b", text)
        if container:
            result["container_number"] = container.group()

        # Booking Number (e.g. BK123456)
        booking = re.search(r"\bBK\d+\b", text, re.IGNORECASE)
        if booking:
            result["booking_number"] = booking.group().upper()

        # Bill of Lading (e.g. BL987654)
        bl = re.search(r"\bBL\d+\b", text, re.IGNORECASE)
        if bl:
            result["bill_of_lading"] = bl.group().upper()

        # ETA (e.g. ETA: 15 July 2026)
        eta = re.search(
            r"ETA[:\s]+([0-9]{1,2}\s+[A-Za-z]+\s+\d{4})",
            text,
            re.IGNORECASE,
        )
        if eta:
            result["eta"] = eta.group(1)

        # Known Ports
        ports = [
            "Nhava Sheva",
            "Mumbai",
            "Chennai",
            "Singapore",
            "Dubai",
            "Rotterdam",
            "Hamburg",
        ]

        for port_name in ports:
            if port_name.lower() in text.lower():
                result["port"] = port_name
                break

        return result