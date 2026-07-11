from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func, or_
from typing import Optional

import csv
from io import StringIO


from app.database.database import get_db
from app.models.email import Email
from app.schemas.email import EmailCreate, EmailResponse
from app.services.email_service import EmailService


router = APIRouter(tags=["Emails"])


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
def dashboard(request: Request):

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
    email_id:int,
    request:Request,
    db:Session=Depends(get_db)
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
            "request":request,
            "email":email
        }
    )







# ==========================
# Dashboard Stats
# ==========================

@router.get("/dashboard/stats")
def dashboard_stats(
    db:Session=Depends(get_db)
):

    total_emails = (
        db.query(func.count(Email.id))
        .scalar()
    )


    high_priority = (
        db.query(func.count(Email.id))
        .filter(
            Email.priority=="High"
        )
        .scalar()
    )


    pending_reply = (
        db.query(func.count(Email.id))
        .filter(
            Email.status=="New"
        )
        .scalar()
    )


    negative_sentiment = (
        db.query(func.count(Email.id))
        .filter(
            Email.sentiment=="Negative"
        )
        .scalar()
    )


    shipment_delays = (
        db.query(func.count(Email.id))
        .filter(
            Email.category=="Shipment Delay"
        )
        .scalar()
    )


    missing_information = (
        db.query(func.count(Email.id))
        .filter(
            Email.missing_fields.isnot(None)
        )
        .scalar()
    )


    completed_replies = (
        db.query(func.count(Email.id))
        .filter(
            Email.auto_reply.isnot(None)
        )
        .scalar()
    )


    avg = (
        db.query(
            func.avg(
                Email.confidence_score
            )
        )
        .scalar()
    )


    avg = round(avg*100,2) if avg else 0



    return {

        "total_emails":total_emails,

        "high_priority":high_priority,

        "pending_reply":pending_reply,

        "negative_sentiment":negative_sentiment,

        "shipment_delays":shipment_delays,

        "missing_information":missing_information,

        "completed_replies":completed_replies,

        "average_confidence":
            f"{avg}%"

    }









# ==========================
# Get All Emails
# ==========================

@router.get(
    "/emails",
    response_model=list[EmailResponse]
)
def get_all_emails(
    db:Session=Depends(get_db)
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

                Email.category.ilike(keyword),

                Email.container_number.ilike(keyword),

                Email.booking_number.ilike(keyword),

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
    db:Session=Depends(get_db)
):

    emails = (
        db.query(Email)
        .order_by(
            Email.id.desc()
        )
        .all()
    )


    output = StringIO()


    writer = csv.writer(output)



    writer.writerow([

        "ID",
        "Customer",
        "Subject",
        "Category",
        "Priority",
        "Sentiment",
        "Confidence",
        "Status",
        "Container",
        "Booking",
        "Bill Of Lading",
        "Port",
        "ETA"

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

            email.container_number,

            email.booking_number,

            email.bill_of_lading,

            email.port,

            email.eta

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
    email_id:int,
    db:Session=Depends(get_db)
):

    email = (

        db.query(Email)
        .filter(
            Email.id==email_id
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
# Delete Email
# ==========================

@router.delete("/emails/{email_id}")
def delete_email(
    email_id:int,
    db:Session=Depends(get_db)
):

    email = (

        db.query(Email)
        .filter(
            Email.id==email_id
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