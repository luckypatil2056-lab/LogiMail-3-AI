class EmailValidator:
    """
    Validates extracted logistics information
    and returns missing required fields.
    """

    @staticmethod
    def find_missing(
        details: dict[str, str | None]
    ) -> list[str]:

        required_fields = {
            "Container Number": details.get("container_number"),
            "Booking Number": details.get("booking_number"),
            "Bill of Lading": details.get("bill_of_lading"),
            "Port": details.get("port"),
            "ETA": details.get("eta"),
        }

        missing = [
            field
            for field, value in required_fields.items()
            if not value
        ]

        return missing