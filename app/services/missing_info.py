class MissingInfoDetector:
    LABELS = {
        "customer_name": "Customer name",
        "shipment_reference": "Shipment, container, booking or Bill of Lading number",
        "origin": "Origin",
        "destination": "Destination",
        "shipment_date": "Expected shipment date",
        "deadline": "Required deadline",
        "requested_action": "Requested action",
        "cargo_weight": "Cargo weight",
        "commodity": "Commodity",
        "invoice_number": "Invoice number",
    }

    REQUIRED: dict[str, tuple[str, ...]] = {
        "Freight Enquiry": ("origin", "destination", "cargo_weight", "commodity"),
        "Booking Request": ("origin", "destination", "shipment_date", "cargo_weight", "commodity"),
        "Shipment Tracking": ("shipment_reference",),
        "Documentation": ("shipment_reference", "requested_action"),
        "Customs Clearance": ("shipment_reference", "requested_action"),
        "Delivery Issue": ("shipment_reference", "requested_action"),
        "Payment or Invoice Issue": ("invoice_number", "requested_action"),
        "Complaint": ("shipment_reference", "requested_action"),
        "General Enquiry": ("customer_name", "requested_action"),
    }

    @staticmethod
    def _has_shipment_reference(extracted: dict[str, str | None]) -> bool:
        return any(
            extracted.get(key)
            for key in ("shipment_number", "container_number", "booking_number", "bill_of_lading")
        )

    @classmethod
    def detect(
        cls,
        category: str,
        extracted: dict[str, str | None],
        customer_name: str | None,
    ) -> list[str]:
        missing: list[str] = []

        for field in cls.REQUIRED.get(category, ()): 
            if field == "customer_name":
                present = bool(customer_name)
            elif field == "shipment_reference":
                present = cls._has_shipment_reference(extracted)
            else:
                present = bool(extracted.get(field))

            if not present:
                missing.append(cls.LABELS[field])

        return missing
