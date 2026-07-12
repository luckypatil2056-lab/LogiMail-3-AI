DETAIL_LABELS = {
    "shipment_number": "Shipment number",
    "container_number": "Container number",
    "booking_number": "Booking number",
    "bill_of_lading": "Bill of Lading",
    "invoice_number": "Invoice number",
    "origin": "Origin",
    "destination": "Destination",
    "vessel_or_flight": "Vessel/flight",
    "shipment_date": "Shipment date",
    "eta": "ETA",
    "deadline": "Deadline",
    "cargo_weight": "Cargo weight",
    "commodity": "Commodity",
}

CATEGORY_OPENINGS = {
    "Freight Enquiry": "Thank you for your freight quotation request.",
    "Booking Request": "Thank you for your shipment booking request.",
    "Shipment Tracking": "We have received your shipment tracking enquiry.",
    "Documentation": "We have received your documentation request.",
    "Customs Clearance": "We have received your customs clearance request.",
    "Delivery Issue": "We are sorry to learn about the delivery issue and have started reviewing it.",
    "Payment or Invoice Issue": "We have received your invoice or payment query.",
    "Complaint": "We are sorry for the inconvenience and have recorded your complaint for priority review.",
    "General Enquiry": "Thank you for contacting our logistics team.",
}


def generate_auto_reply(
    customer_name: str | None,
    category: str,
    extracted: dict[str, str | None],
    missing_fields: list[str],
    recommended_action: str,
) -> str:
    name = customer_name or "Customer"
    lines = [f"Dear {name},", "", CATEGORY_OPENINGS.get(category, CATEGORY_OPENINGS["General Enquiry"])]

    received = [
        f"- {label}: {extracted[key]}"
        for key, label in DETAIL_LABELS.items()
        if extracted.get(key)
    ]
    if received:
        lines.extend(["", "Information received:", *received])

    if missing_fields:
        lines.extend(["", "To proceed, please provide:", *[f"- {field}" for field in missing_fields]])
    else:
        lines.extend(["", "The available information appears sufficient for our initial review."])

    lines.extend([
        "",
        "Our team will review the request and update you with the next step shortly.",
        "",
        "Kind regards,",
        "Logistics Operations Team",
    ])
    return "\n".join(lines)
