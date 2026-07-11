from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from typing import Optional

from collections import Counter

import csv
from io import StringIO


from app.database.database import get_db
from app.models.email import Email
from app.schemas.email import EmailCreate, EmailResponse

from app.services.email_service import EmailService


router = APIRouter(
    tags=["Emails"]
)


templates = Jinja2Templates(
    directory="app/templates"
)





# ==========================
# Dashboard Home
# ==========================

@router.get(
    "/dashboard",
    response_class=HTMLResponse
)
def dashboard(
    request: Request
):

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request
        }
    )







# ==========================
# Email Detail
# ==========================

@router.get(
    "/dashboard/email/{email_id}",
    response_class=HTMLResponse
)
def email_detail(
    email_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    email = (
        db.query(Email)
        .filter(
            Email.id == email_id
        )
        .first()
    )


    if not email:

        raise HTTPException(
            status_code=404,
            detail="Email not found"
        )


    return templates.TemplateResponse(
        "email_detail.html",
        {
            "request": request,
            "email": email
        }
    )








# ==========================
# Dashboard Stats + Analytics
# ==========================

@router.get("/dashboard/stats")
def dashboard_stats(
    db: Session = Depends(get_db)
):

    emails = (
        db.query(Email)
        .all()
    )


    total_emails = len(emails)


    high_priority = 0

    pending_reply = 0

    negative_sentiment = 0

    shipment_delays = 0

    missing_information = 0

    completed_replies = 0


    confidence_total = 0



    priority_distribution = Counter()

    sentiment_distribution = Counter()

    category_distribution = Counter()



    for email in emails:


        # ----------------------
        # KPI DATA
        # ----------------------


        if email.priority == "High":

            high_priority += 1



        if str(email.status) == "New":

            pending_reply += 1



        if email.sentiment == "Negative":

            negative_sentiment += 1



        if email.category == "Shipment Delay":

            shipment_delays += 1



        if (
            email.missing_fields
            and email.missing_fields != "None"
        ):

            missing_information += 1



        if email.auto_reply:

            completed_replies += 1



        confidence_total += (
            email.confidence_score or 0
        )



        # ----------------------
        # CHART DATA
        # ----------------------


        priority_distribution[
            email.priority or "Unknown"
        ] += 1



        sentiment_distribution[
            email.sentiment or "Unknown"
        ] += 1



        category_distribution[
            email.category or "Unknown"
        ] += 1





    average_confidence = (

        round(
            (confidence_total / total_emails) * 100,
            2
        )

        if total_emails

        else 0

    )



    return {


        # KPI Cards

        "total_emails":
            total_emails,


        "high_priority":
            high_priority,


        "pending_reply":
            pending_reply,


        "negative_sentiment":
            negative_sentiment,


        "shipment_delays":
            shipment_delays,


        "missing_information":
            missing_information,


        "completed_replies":
            completed_replies,


        "average_confidence":
            f"{average_confidence}%",



        # Charts

        "priority_distribution":
            dict(priority_distribution),


        "sentiment_distribution":
            dict(sentiment_distribution),


        "category_distribution":
            dict(category_distribution)

    }
# ==========================
# Get All Emails
# ==========================

@router.get(
    "/emails",
    response_model=list[EmailResponse]
)
def get_all_emails(
    db: Session = Depends(get_db)
):

    return (
        db.query(Email)
        .order_by(
            Email.id.desc()
        )
        .all()
    )









# ==========================
# Search Emails
# ==========================

@router.get("/emails/search")
def search_emails(

    q: str = "",

    priority: Optional[str] = None,

    sentiment: Optional[str] = None,

    category: Optional[str] = None,

    db: Session = Depends(get_db)

):


    query = db.query(Email)



    if q:


        keyword = f"%{q}%"



        query = query.filter(

            or_(

                Email.customer_name.ilike(keyword),

                Email.subject.ilike(keyword),

                Email.email_body.ilike(keyword),

                Email.category.ilike(keyword),

                Email.container_number.ilike(keyword),

                Email.booking_number.ilike(keyword),

                Email.bill_of_lading.ilike(keyword),

                Email.port.ilike(keyword)

            )

        )





    if priority:


        query = query.filter(

            Email.priority == priority

        )





    if sentiment:


        query = query.filter(

            Email.sentiment == sentiment

        )





    if category:


        query = query.filter(

            Email.category == category

        )




    return (

        query
        .order_by(
            Email.id.desc()
        )
        .all()

    )









# ==========================
# CSV Export
# ==========================

@router.get("/emails/export")
def export_emails(
    db: Session = Depends(get_db)
):


    emails = (

        db.query(Email)
        .order_by(
            Email.id.desc()
        )
        .all()

    )



    output = StringIO()



    writer = csv.writer(
        output
    )



    writer.writerow([


        "ID",

        "Customer",

        "Subject",

        "Category",

        "Priority",

        "Sentiment",

        "Confidence",

        "Status",

        "Thread ID",

        "Container",

        "Booking",

        "Bill Of Lading",

        "Port",

        "ETA",

        "Missing Information"

    ])





    for email in emails:


        writer.writerow([


            email.id,


            email.customer_name,


            email.subject,


            email.category,


            email.priority,


            email.sentiment,


            email.confidence_score,


            email.status,


            email.thread_id,


            email.container_number,


            email.booking_number,


            email.bill_of_lading,


            email.port,


            email.eta,


            email.missing_information

        ])





    output.seek(0)



    return StreamingResponse(

        output,

        media_type="text/csv",

        headers={

            "Content-Disposition":

            "attachment; filename=logimail_emails.csv"

        }

    )
# ==========================
# Get Single Email
# ==========================

@router.get(
    "/emails/{email_id}",
    response_model=EmailResponse
)
def get_email(
    email_id: int,
    db: Session = Depends(get_db)
):

    email = (
        db.query(Email)
        .filter(
            Email.id == email_id
        )
        .first()
    )


    if not email:

        raise HTTPException(
            status_code=404,
            detail="Email not found"
        )


    return email







# ==========================
# Create Email
# ==========================

@router.post(
    "/emails",
    response_model=EmailResponse
)
def create_email(
    data: EmailCreate,
    db: Session = Depends(get_db)
):

    return EmailService.create_email(
        db,
        data
    )









# ==========================
# Delete Email
# ==========================

@router.delete(
    "/emails/{email_id}"
)
def delete_email(
    email_id: int,
    db: Session = Depends(get_db)
):


    email = (

        db.query(Email)
        .filter(
            Email.id == email_id
        )
        .first()

    )


    if not email:


        raise HTTPException(

            status_code=404,

            detail="Email not found"

        )



    db.delete(email)

    db.commit()



    return {


        "message":

        "Email deleted successfully"


    }