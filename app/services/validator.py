class EmailValidator:

    @staticmethod
    def find_missing(details: dict[str, str | None]) -> str:

        missing = []

        if not details["container_number"]:
            missing.append("Container Number")

        if not details["booking_number"]:
            missing.append("Booking Number")

        if not details["bill_of_lading"]:
            missing.append("Bill of Lading")

        if not details["port"]:
            missing.append("Port")

        if not details["eta"]:
            missing.append("ETA")

        if not missing:
            return "None"

        return ", ".join(missing)