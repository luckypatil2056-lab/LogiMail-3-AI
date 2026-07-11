def generate_auto_reply(
    customer_name: str | None,
    category: str,
    extracted: dict,
    missing_fields: list[str]
):

    if not customer_name:
        customer_name = "Customer"


    greeting = f"Dear {customer_name},\n\n"


    category_messages = {

        "Shipment Delay":
            "Thank you for informing us about the shipment delay.",

        "Booking Request":
            "Thank you for your booking request.",

        "Container Tracking":
            "We have received your container tracking request.",

        "Bill of Lading":
            "We have received your Bill of Lading request.",

        "General Inquiry":
            "Thank you for contacting us."
    }


    body = category_messages.get(
        category,
        "Thank you for contacting us."
    )


    details = []


    if extracted.get("container_number"):
        details.append(
            f"Container Number: {extracted['container_number']}"
        )


    if extracted.get("booking_number"):
        details.append(
            f"Booking Number: {extracted['booking_number']}"
        )


    if extracted.get("bill_of_lading"):
        details.append(
            f"Bill of Lading: {extracted['bill_of_lading']}"
        )


    if extracted.get("port"):
        details.append(
            f"Port: {extracted['port']}"
        )


    if extracted.get("eta"):
        details.append(
            f"ETA: {extracted['eta']}"
        )


    detail_text = ""


    if details:

        detail_text = "\n\nInformation received:\n"

        detail_text += "\n".join(
            f"- {item}"
            for item in details
        )



    missing_text = ""


    if missing_fields:

        missing_text = "\n\nTo process your request, please provide:\n"

        missing_text += "\n".join(
            f"- {field}"
            for field in missing_fields
        )



    closing = (

        "\n\nOnce we receive the required information, "
        "our logistics team will assist you as quickly as possible."

        "\n\nKind regards,\n"
        "LogiMail AI"

    )


    return (
        greeting
        + body
        + detail_text
        + missing_text
        + closing
    )