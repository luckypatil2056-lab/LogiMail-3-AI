# Assumptions, Known Limitations and Next Features

## Assumptions

- Most incoming messages are written in English.
- Shipment references follow recognizable alphanumeric formats.
- Users review every suggested reply before using it.
- SQLite is sufficient for the assignment demonstration.

## Known limitations

- Free-form dates and locations can be ambiguous.
- Rule-based classification may struggle when an email contains several unrelated requests.
- Sentiment rules cannot detect sarcasm or every regional expression.
- Duplicate detection currently checks exact normalized subject and body text.

## Features to build next

- User authentication and roles
- Alembic migrations
- Audit history for status and reply changes
- Carrier tracking API integration
- Optional open-source transformer classification
- Email inbox integration with human approval
- PostgreSQL deployment and automated CI/CD
