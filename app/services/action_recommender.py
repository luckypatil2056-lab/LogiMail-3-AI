class ActionRecommender:
    ACTIONS = {
        "Freight Enquiry": "Forward the request to the pricing team and prepare a freight quotation.",
        "Booking Request": "Verify route capacity and forward the request to the booking team.",
        "Shipment Tracking": "Verify the latest shipment status with the carrier and update the customer.",
        "Documentation": "Forward the case to the documentation team for document verification or issuance.",
        "Customs Clearance": "Contact the customs clearance team and verify the release requirements.",
        "Delivery Issue": "Open an operations investigation and confirm the recovery or delivery plan.",
        "Payment or Invoice Issue": "Forward the invoice dispute to finance for validation and correction.",
        "Complaint": "Escalate the complaint to the customer service manager and record corrective action.",
        "General Enquiry": "Review the enquiry and assign it to the appropriate operations team.",
    }

    @classmethod
    def recommend(cls, category: str, priority: str, missing: list[str]) -> str:
        action = cls.ACTIONS.get(category, cls.ACTIONS["General Enquiry"])
        parts = []
        if priority == "Critical":
            parts.append("Escalate immediately to the duty operations manager.")
        elif priority == "High":
            parts.append("Assign this case for priority handling.")

        if missing:
            parts.append("Request the missing information before final processing: " + ", ".join(missing) + ".")

        parts.append(action)
        return " ".join(parts)
