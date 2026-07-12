from typing import Final

CATEGORIES: Final[list[str]] = [
    "Freight Enquiry",
    "Booking Request",
    "Shipment Tracking",
    "Documentation",
    "Customs Clearance",
    "Delivery Issue",
    "Payment or Invoice Issue",
    "Complaint",
    "General Enquiry",
]

PRIORITIES: Final[list[str]] = ["Critical", "High", "Medium", "Low"]

SENTIMENTS: Final[list[str]] = [
    "Positive",
    "Neutral",
    "Frustrated",
    "Angry",
    "Urgent",
]

STATUSES: Final[list[str]] = [
    "New",
    "Under Review",
    "Action Taken",
    "Closed",
]
