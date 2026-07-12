# LogiMail AI

**Intelligent Shipment Email Classification and Action Assistant**

LogiMail AI is a rule-based logistics email intelligence application built with FastAPI. It accepts pasted emails or uploaded `.txt` files, classifies each message, extracts shipment information, identifies urgency and customer sentiment, detects missing information, recommends the next operational action, and generates a professional reply that an employee can review and edit.

The application does not require a paid AI API and never sends emails automatically.

---

## Table of Contents

- [Project Objective](#project-objective)
- [Key Features](#key-features)
- [Supported Categories](#supported-categories)
- [Information Extracted](#information-extracted)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Adding Sample Emails](#adding-sample-emails)
- [Using the Application](#using-the-application)
- [API Endpoints](#api-endpoints)
- [Testing](#testing)
- [Rule-Based Processing Pipeline](#rule-based-processing-pipeline)
- [Database and Migration Behaviour](#database-and-migration-behaviour)
- [Assignment Requirement Coverage](#assignment-requirement-coverage)
- [Known Limitations](#known-limitations)
- [Production Improvements](#production-improvements)
- [Troubleshooting](#troubleshooting)
- [Academic Use](#academic-use)

---

## Project Objective

Logistics teams receive large numbers of emails relating to bookings, tracking, customs, documentation, delivery problems, invoice disputes, and customer complaints. Manually reading and routing every message can delay operational action.

LogiMail AI helps by converting unstructured email text into structured operational information.

For every processed email, the application attempts to provide:

- Email category
- Extracted shipment information
- Priority and priority explanation
- Customer sentiment
- Missing-information detection
- Recommended operational action
- Editable professional reply
- Workflow status
- Confidence score

---

## Key Features

### Email input

- Paste an email directly into the dashboard
- Optionally enter the customer name
- Upload a UTF-8 `.txt` email file
- Maximum upload size of 1 MB
- Process realistic logistics sample emails

### Email intelligence

- Rule-based email classification
- Regex and pattern-based entity extraction
- Dynamic confidence score
- Four-level priority engine
- Priority explanation
- Five customer sentiment labels
- Category-aware missing-information validation
- Recommended action generation
- Professional editable reply generation
- Duplicate email detection
- Conversation thread detection

### Dashboard and workflow

- Total emails processed
- Critical and high-priority count
- Complaint count
- Emails awaiting action
- Average confidence score
- Category, priority, sentiment, and status charts
- Recent processed emails
- Keyword search
- Category filter
- Priority filter
- Sentiment filter
- Status filter
- Date range filter
- CSV export
- Workflow status updates
- Editable suggested replies
- Email deletion

### Workflow statuses

- New
- Under Review
- Action Taken
- Closed

---

## Supported Categories

LogiMail AI classifies emails into one of these nine categories:

1. Freight Enquiry
2. Booking Request
3. Shipment Tracking
4. Documentation
5. Customs Clearance
6. Delivery Issue
7. Payment or Invoice Issue
8. Complaint
9. General Enquiry

---

## Information Extracted

The extraction engine attempts to identify:

- Customer name
- Shipment number
- Container number
- Booking number
- Bill of Lading number
- Invoice number
- Origin
- Destination
- Vessel or flight
- Shipment date
- ETA
- Deadline
- Requested action
- Cargo weight
- Commodity

A field is displayed as **Not found** when the information is not clearly present in the email.

---

## Technology Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI |
| Web server | Uvicorn |
| Database | SQLite |
| ORM | SQLAlchemy 2 |
| Validation | Pydantic 2 |
| Templates | Jinja2 |
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| Charts | Chart.js |
| File upload | python-multipart |
| Testing | pytest, HTTPX |
| Configuration | pydantic-settings, python-dotenv |

The application is designed to work without any paid AI service.

---

## System Architecture

```mermaid
flowchart TD
    U[User] --> UI[HTML CSS JavaScript Dashboard]
    UI --> API[FastAPI Routes]

    API --> ES[Email Processing Service]

    ES --> C[Rule-Based Classifier]
    ES --> X[Regex Entity Extractor]
    ES --> P[Priority Engine]
    ES --> S[Sentiment Analyzer]
    ES --> M[Missing Information Detector]
    ES --> A[Action Recommender]
    ES --> R[Reply Generator]
    ES --> T[Thread Detector]
    ES --> D[Duplicate Detector]

    ES --> REP[SQLAlchemy Repository]
    REP --> DB[(SQLite Database)]

    API --> AN[Analytics Service]
    AN --> DB
```

### Processing flow

```text
Email input
    ↓
Validation
    ↓
Classification
    ↓
Shipment information extraction
    ↓
Priority and sentiment analysis
    ↓
Missing-information detection
    ↓
Recommended action and reply generation
    ↓
Thread and duplicate detection
    ↓
SQLite storage
    ↓
Dashboard and workflow management
```

A standalone Mermaid architecture diagram is also available in:

```text
docs/architecture.md
```

---

## Project Structure

```text
logimail-3-ai/
├── app/
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   ├── config.py
│   │   ├── constants.py
│   │   └── logger.py
│   ├── database/
│   │   ├── base.py
│   │   ├── database.py
│   │   └── migrations.py
│   ├── models/
│   │   └── email.py
│   ├── repositories/
│   │   └── email_repository.py
│   ├── schemas/
│   │   └── email.py
│   ├── services/
│   │   ├── action_recommender.py
│   │   ├── analytics.py
│   │   ├── auto_reply.py
│   │   ├── classifier.py
│   │   ├── duplicate_detector.py
│   │   ├── email_service.py
│   │   ├── extractor.py
│   │   ├── missing_info.py
│   │   ├── priority.py
│   │   ├── sentiment.py
│   │   ├── thread_detector.py
│   │   └── validator.py
│   ├── static/
│   │   ├── css/
│   │   │   └── dashboard.css
│   │   └── js/
│   │       ├── dashboard.js
│   │       ├── email_detail.js
│   │       └── emails.js
│   ├── templates/
│   │   ├── base.html
│   │   ├── email_detail.html
│   │   ├── emails.html
│   │   └── index.html
│   └── main.py
├── docs/
│   ├── architecture.md
│   └── assumptions_and_limitations.md
├── sample_data/
│   └── emails.json
├── tests/
│   ├── test_api.py
│   ├── test_classifier.py
│   ├── test_extractor.py
│   ├── test_missing_info.py
│   ├── test_priority.py
│   └── test_sentiment.py
├── .env.example
├── .gitignore
├── pytest.ini
├── requirements.txt
├── run.py
├── seed_data.py
└── README.md
```

---

## Installation

### Prerequisites

- Python 3.10 or newer
- pip
- A modern web browser
- Git, if cloning from GitHub

Check Python:

```bash
python3 --version
```

### macOS or Linux

Open Terminal and run:

```bash
cd ~/Desktop/logimail-3-ai

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
```

When the environment is active, the Terminal prompt should begin with:

```text
(.venv)
```

### Windows PowerShell

```powershell
cd path\to\logimail-3-ai

python -m venv .venv
.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Configuration

The default configuration is suitable for local development.

Copy the example environment file:

```bash
cp .env.example .env
```

Default values:

```env
APP_NAME=LogiMail AI
APP_VERSION=2.0.0
DEBUG=True
DATABASE_URL=sqlite:///./logimail.db
LOG_LEVEL=INFO
```

The `.env` file should not be committed to Git.

---

## Running the Application

### Method 1: Uvicorn command

```bash
cd ~/Desktop/logimail-3-ai
source .venv/bin/activate
python -m uvicorn app.main:app --reload
```

### Method 2: Run script

```bash
python run.py
```

Open the application:

```text
http://127.0.0.1:8000
```

Dashboard:

```text
http://127.0.0.1:8000/dashboard
```

Email list:

```text
http://127.0.0.1:8000/dashboard/emails
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

Keep the Terminal window running while using the application. Stop the server with:

```text
Control + C
```

---

## Adding Sample Emails

The project includes 30 realistic logistics sample emails across the supported categories.

Run:

```bash
cd ~/Desktop/logimail-3-ai
source .venv/bin/activate
python seed_data.py
```

The duplicate detector prevents exact duplicate sample messages from being inserted repeatedly.

Sample data is stored in:

```text
sample_data/emails.json
```

---

## Using the Application

### Process a pasted email

1. Open the dashboard.
2. Enter the customer name if available.
3. Enter the subject.
4. Paste the email body.
5. Click **Analyze and save email**.
6. Review the classification and extracted information.
7. Review the missing-information warning.
8. Review the recommended action.
9. Edit the suggested reply when necessary.
10. Update the workflow status.

### Upload a text email

1. Open the `.txt` upload section.
2. Enter the customer name if available.
3. Enter a subject, or allow the filename to become the subject.
4. Select a UTF-8 `.txt` file.
5. Upload and process the file.

Upload rules:

- Only `.txt` files are accepted.
- Maximum file size is 1 MB.
- The file must contain UTF-8 text.
- Empty or extremely short files are rejected.

### Search and filter

The Emails page supports:

- General keyword search
- Category
- Priority
- Sentiment
- Status
- Start date
- End date

Search includes customer name, subject, body, category, shipment number, container number, booking number, Bill of Lading, invoice number, origin, and destination.

### Export CSV

The CSV export contains:

- ID and creation time
- Customer and subject
- Category, priority, reason, and sentiment
- Confidence and workflow status
- Thread ID
- Extracted shipment information
- Missing information
- Recommended action

The export respects the active search and filter selections.

---

## API Endpoints

### Dashboard pages

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Redirect to dashboard |
| GET | `/dashboard` | Main dashboard |
| GET | `/dashboard/emails` | Searchable email list |
| GET | `/dashboard/email/{email_id}` | Email detail page |
| GET | `/dashboard/stats` | Dashboard analytics data |

### Email API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/emails` | Return all processed emails |
| GET | `/emails/search` | Search and filter emails |
| GET | `/emails/export` | Export filtered records to CSV |
| GET | `/emails/{email_id}` | Return one email |
| POST | `/emails` | Process an email using JSON |
| POST | `/emails/form` | Process a pasted form email |
| POST | `/emails/upload` | Upload and process a `.txt` email |
| PATCH | `/emails/{email_id}/status` | Update workflow status |
| PATCH | `/emails/{email_id}/reply` | Save an edited reply |
| DELETE | `/emails/{email_id}` | Delete an email |

### Example JSON request

```json
{
  "customer_name": "ABC Imports",
  "subject": "Urgent customs cargo release",
  "email_body": "Container MSCU1234567 is held at Mumbai customs. Please release it before 4 PM today to avoid demurrage."
}
```

Example request using `curl`:

```bash
curl -X POST "http://127.0.0.1:8000/emails" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "ABC Imports",
    "subject": "Urgent customs cargo release",
    "email_body": "Container MSCU1234567 is held at Mumbai customs. Please release it before 4 PM today to avoid demurrage."
  }'
```

---

## Testing

Activate the virtual environment and run:

```bash
cd ~/Desktop/logimail-3-ai
source .venv/bin/activate
python -m pytest -q
```

The test suite covers:

- API creation and root redirect
- Freight enquiry classification
- Invoice dispute classification
- Shipment information extraction
- Commodity extraction
- Prevention of false shipment and vessel extraction
- Category-aware missing-information detection
- Critical customs and demurrage priority
- High-priority quotation deadline behaviour
- Urgent sentiment
- Angry sentiment

The current corrected project should report:

```text
11 passed
```

---

## Rule-Based Processing Pipeline

### 1. Validation

The validator checks:

- Required subject and email body
- Minimum text length
- File type and encoding for uploads
- Allowed workflow values

### 2. Classification

The classifier uses logistics keywords and weighted rules to select one of the nine supported categories.

Examples:

- `quotation`, `rate`, `freight cost` → Freight Enquiry
- `booking`, `reserve space` → Booking Request
- `track`, `status`, `ETA` → Shipment Tracking
- `BL correction`, `shipping instructions`, `POD` → Documentation
- `customs`, `clearance`, `cargo release` → Customs Clearance
- `delay`, `damaged cargo`, `delivery problem` → Delivery Issue
- `invoice`, `payment`, `overcharge` → Payment or Invoice Issue
- `complaint`, `unacceptable`, `poor service` → Complaint

### 3. Extraction

Compiled regular expressions and contextual patterns identify shipment references and operational details.

### 4. Priority

The priority engine produces:

- Critical
- High
- Medium
- Low

Signals can include:

- Same-day deadline
- Immediate operational request
- Customs hold
- Cargo release risk
- Demurrage
- Delivery failure
- Strong urgent wording
- Customer complaint

The engine also stores a readable priority explanation.

### 5. Sentiment

Supported labels:

- Positive
- Neutral
- Frustrated
- Angry
- Urgent

### 6. Missing-information detection

Required fields differ by category.

For example, a booking request may require:

- Origin
- Destination
- Cargo weight
- Commodity
- Shipment date

A tracking request may require a shipment, container, booking, or Bill of Lading reference.

### 7. Recommended action

The system suggests an operational action such as:

- Forward to the pricing team
- Verify carrier status
- Request missing shipping instructions
- Contact the customs clearance team
- Forward the dispute to finance
- Escalate a complaint to customer service

### 8. Suggested reply

The generated reply is:

- Short
- Professional
- Editable
- Stored in the database
- Never sent automatically

---

## Database and Migration Behaviour

The default database is:

```text
logimail.db
```

SQLAlchemy manages the application model.

A lightweight startup migration adds missing columns to an older SQLite database. This allows the updated application to retain previously processed emails.

For development:

- Back up `logimail.db` before major changes.
- Do not commit the database to Git.
- Do not delete the database unless a clean reset is required.

For a production deployment, replace the lightweight startup migration with Alembic migrations and use PostgreSQL.

---

## Assignment Requirement Coverage

| Requirement | Implementation |
|---|---|
| Paste email | Dashboard form |
| Upload `.txt` file | Upload endpoint and dashboard form |
| Optional customer name | Supported for pasted and uploaded emails |
| At least 30 sample emails | `sample_data/emails.json` and `seed_data.py` |
| Email classification | Nine-category rule-based classifier |
| Shipment extraction | Regex and contextual extraction engine |
| Priority | Critical, High, Medium, Low |
| Priority explanation | Stored as `priority_reason` |
| Sentiment | Positive, Neutral, Frustrated, Angry, Urgent |
| Missing information | Category-aware detector |
| Recommended action | Action recommender service |
| Suggested response | Editable reply generator |
| No automatic sending | Application stores replies only |
| Dashboard KPIs | Main dashboard |
| Charts | Chart.js dashboard visualizations |
| Search and filters | Emails page |
| Workflow status | Four supported statuses |
| CSV export | Filter-aware export endpoint |
| Database storage | SQLite and SQLAlchemy |
| Independent logic | Rules, regex, scoring, validation, and repositories |
| Architecture diagram | `docs/architecture.md` |
| Assumptions and limitations | `docs/assumptions_and_limitations.md` |
| Automated tests | pytest suite |

---

## Known Limitations

- The application primarily expects English-language emails.
- Rule-based classification may struggle when one email contains several unrelated requests.
- Regex extraction works best when shipment references are clearly labelled.
- Free-form dates, locations, vessel names, and requested actions can be ambiguous.
- Sentiment rules cannot reliably detect sarcasm or every regional expression.
- Duplicate detection currently relies mainly on normalized subject and body text.
- SQLite is suitable for a demonstration but not ideal for high-concurrency production use.
- The application does not connect directly to a customer inbox, carrier, customs portal, or finance system.
- Suggested replies must always be reviewed by a human employee.

More detail is available in:

```text
docs/assumptions_and_limitations.md
```

---

## Production Improvements

Recommended future improvements:

1. Authentication and role-based access
2. Team and employee assignment
3. SLA deadline and overdue tracking
4. Internal operational notes
5. Full email activity timeline
6. Manual correction and audit history
7. Bulk workflow actions
8. Carrier tracking API integration
9. Customs and finance system integration
10. PostgreSQL database
11. Alembic migration management
12. Background task queue
13. Optional open-source transformer classifier
14. Email inbox integration with human approval
15. Automated CI/CD and production monitoring

---

## Troubleshooting

### Browser shows `ERR_CONNECTION_REFUSED`

The FastAPI server is not running.

Run:

```bash
cd ~/Desktop/logimail-3-ai
source .venv/bin/activate
python -m uvicorn app.main:app --reload
```

Keep the Terminal open.

### `No such file or directory`

Confirm the project location:

```bash
find ~ -maxdepth 4 -type d -iname "logimail*" 2>/dev/null
```

Then use the exact path returned.

### Virtual environment is not active

Run:

```bash
source ~/Desktop/logimail-3-ai/.venv/bin/activate
```

### Port 8000 is already in use

Find the process:

```bash
lsof -i :8000
```

Stop it using its process ID:

```bash
kill <PID>
```

Then restart Uvicorn.

### Database column error

First make a backup:

```bash
cp logimail.db logimail_backup.db
```

Restart the application so the startup migration can add missing columns.

### Charts do not appear

- Hard refresh using `Command + Shift + R`
- Confirm JavaScript is enabled
- Check the browser developer console
- Confirm `/dashboard/stats` returns JSON
- Temporarily disable browser shields for `127.0.0.1` when necessary

### Tests show fewer than 11 tests

Check discovered tests:

```bash
grep -R "^def test_" -n tests
```

Then rerun:

```bash
python -m pytest -q
```

---

## Academic Use

This project demonstrates independent application logic rather than forwarding the complete email to a general-purpose chatbot.

The project includes:

- Rule-based classification
- Compiled regular expressions
- Priority scoring
- Dynamic confidence calculation
- Database storage
- Category-aware validation
- Human-editable recommendations
- Automated tests
- Dashboard analytics

LogiMail AI is intended as an academic and portfolio project. Any use with real customer data should add authentication, access controls, encryption, retention rules, audit logging, and organizational privacy review.
