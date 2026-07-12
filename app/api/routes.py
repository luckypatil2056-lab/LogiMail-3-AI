import csv
from datetime import date
from io import StringIO
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, Request, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.config import BASE_DIR
from app.core.constants import CATEGORIES, PRIORITIES, SENTIMENTS, STATUSES
from app.database.database import get_db
from app.models.email import Email, utc_now
from app.repositories.email_repository import EmailRepository
from app.schemas.email import EmailCreate, EmailReplyUpdate, EmailResponse, EmailStatusUpdate
from app.services.analytics import AnalyticsService
from app.services.email_service import EmailService

router = APIRouter(tags=["LogiMail AI"])
templates = Jinja2Templates(directory=str(BASE_DIR / "app" / "templates"))


def template_context(request: Request, **kwargs: object) -> dict:
    return {
        "request": request,
        "categories": CATEGORIES,
        "priorities": PRIORITIES,
        "sentiments": SENTIMENTS,
        "statuses": STATUSES,
        **kwargs,
    }


@router.get("/", include_in_schema=False)
def root() -> RedirectResponse:
    return RedirectResponse(url="/dashboard", status_code=307)


@router.get("/dashboard", response_class=HTMLResponse, include_in_schema=False)
def dashboard(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("index.html", template_context(request))


@router.get("/dashboard/emails", response_class=HTMLResponse, include_in_schema=False)
def emails_page(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("emails.html", template_context(request))


@router.get("/dashboard/email/{email_id}", response_class=HTMLResponse, include_in_schema=False)
def email_detail(email_id: int, request: Request, db: Session = Depends(get_db)) -> HTMLResponse:
    email = EmailRepository.get_by_id(db, email_id)
    if not email:
        raise HTTPException(status_code=404, detail="Email not found")
    return templates.TemplateResponse(
        "email_detail.html",
        template_context(request, email=email),
    )


@router.get("/dashboard/stats")
def dashboard_stats(db: Session = Depends(get_db)) -> dict:
    return AnalyticsService.dashboard_summary(db)


@router.get("/emails", response_model=list[EmailResponse])
def get_all_emails(db: Session = Depends(get_db)) -> list[Email]:
    return EmailRepository.get_all(db)


@router.get("/emails/search", response_model=list[EmailResponse])
def search_emails(
    q: str = "",
    priority: str | None = None,
    sentiment: str | None = None,
    category: str | None = None,
    status: str | None = None,
    date_from: date | None = None,
    date_to: date | None = None,
    db: Session = Depends(get_db),
) -> list[Email]:
    return EmailRepository.search(
        db,
        q=q,
        priority=priority,
        sentiment=sentiment,
        category=category,
        status=status,
        date_from=date_from,
        date_to=date_to,
    )


@router.get("/emails/export")
def export_emails(
    q: str = "",
    priority: str | None = None,
    sentiment: str | None = None,
    category: str | None = None,
    status: str | None = None,
    date_from: date | None = None,
    date_to: date | None = None,
    db: Session = Depends(get_db),
) -> StreamingResponse:
    emails = EmailRepository.search(
        db, q=q, priority=priority, sentiment=sentiment, category=category,
        status=status, date_from=date_from, date_to=date_to,
    )

    output = StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "ID", "Created At", "Customer", "Subject", "Category", "Priority",
        "Priority Reason", "Sentiment", "Confidence", "Status", "Thread ID",
        "Shipment Number", "Container", "Booking", "Bill of Lading", "Invoice",
        "Origin", "Destination", "Vessel/Flight", "Shipment Date", "ETA",
        "Deadline", "Requested Action", "Cargo Weight", "Commodity",
        "Missing Information", "Recommended Action",
    ])
    for email in emails:
        writer.writerow([
            email.id, email.created_at, email.customer_name, email.subject, email.category,
            email.priority, email.priority_reason, email.sentiment, email.confidence_score,
            email.status, email.thread_id, email.shipment_number, email.container_number,
            email.booking_number, email.bill_of_lading, email.invoice_number, email.origin,
            email.destination, email.vessel_or_flight, email.shipment_date, email.eta,
            email.deadline, email.requested_action, email.cargo_weight, email.commodity,
            email.missing_information, email.recommended_action,
        ])
    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=logimail_emails.csv"},
    )


@router.get("/emails/{email_id}", response_model=EmailResponse)
def get_email(email_id: int, db: Session = Depends(get_db)) -> Email:
    email = EmailRepository.get_by_id(db, email_id)
    if not email:
        raise HTTPException(status_code=404, detail="Email not found")
    return email


@router.post("/emails", response_model=EmailResponse, status_code=201)
def create_email(data: EmailCreate, db: Session = Depends(get_db)) -> Email:
    return EmailService.create_email(db, data)


@router.post("/emails/form", response_model=EmailResponse, status_code=201)
def create_email_form(
    subject: str = Form(...),
    email_body: str = Form(...),
    customer_name: str | None = Form(None),
    db: Session = Depends(get_db),
) -> Email:
    return EmailService.create_email(
        db,
        EmailCreate(subject=subject, email_body=email_body, customer_name=customer_name),
    )


@router.post("/emails/upload", response_model=EmailResponse, status_code=201)
async def upload_email(
    file: UploadFile = File(...),
    customer_name: str | None = Form(None),
    subject: str | None = Form(None),
    db: Session = Depends(get_db),
) -> Email:
    filename = file.filename or "uploaded_email.txt"
    if Path(filename).suffix.lower() != ".txt":
        raise HTTPException(status_code=400, detail="Only .txt files are supported")

    raw = await file.read()
    if len(raw) > 1_000_000:
        raise HTTPException(status_code=400, detail="The file is too large. Maximum size is 1 MB")
    try:
        body = raw.decode("utf-8-sig").strip()
    except UnicodeDecodeError as exc:
        raise HTTPException(status_code=400, detail="The file must use UTF-8 text encoding") from exc
    if len(body) < 10:
        raise HTTPException(status_code=400, detail="The uploaded email is empty or too short")

    final_subject = (subject or Path(filename).stem.replace("_", " ").title()).strip()
    return EmailService.create_email(
        db,
        EmailCreate(subject=final_subject, email_body=body, customer_name=customer_name),
    )


@router.patch("/emails/{email_id}/status", response_model=EmailResponse)
def update_email_status(
    email_id: int,
    data: EmailStatusUpdate,
    db: Session = Depends(get_db),
) -> Email:
    email = EmailRepository.get_by_id(db, email_id)
    if not email:
        raise HTTPException(status_code=404, detail="Email not found")
    email.status = data.status
    email.updated_at = utc_now()
    db.commit()
    db.refresh(email)
    return email


@router.patch("/emails/{email_id}/reply", response_model=EmailResponse)
def update_email_reply(
    email_id: int,
    data: EmailReplyUpdate,
    db: Session = Depends(get_db),
) -> Email:
    email = EmailRepository.get_by_id(db, email_id)
    if not email:
        raise HTTPException(status_code=404, detail="Email not found")
    email.auto_reply = data.auto_reply.strip()
    email.updated_at = utc_now()
    db.commit()
    db.refresh(email)
    return email


@router.delete("/emails/{email_id}")
def delete_email(email_id: int, db: Session = Depends(get_db)) -> dict[str, str]:
    email = EmailRepository.get_by_id(db, email_id)
    if not email:
        raise HTTPException(status_code=404, detail="Email not found")
    EmailRepository.delete(db, email)
    return {"message": "Email deleted successfully"}
