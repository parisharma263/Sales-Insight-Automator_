from fastapi import APIRouter, UploadFile, File, Form, HTTPException, status
from pydantic import EmailStr
import os
from app.services.data_processor import process_sales_data
from app.services.ai_summary_service import generate_sales_summary
from app.services.email_service import send_sales_summary_email

router = APIRouter()

MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB
ALLOWED_EXTENSIONS = {".csv", ".xlsx"}

@router.post("/upload-sales-data", tags=["sales"])
async def upload_sales_data(
    email: EmailStr = Form(...),
    file: UploadFile = File(...)
):
    # 1. Validate File Extension
    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file type. Only {', '.join(ALLOWED_EXTENSIONS)} are allowed."
        )

    # 2. Validate File Size
    file_content = await file.read()
    file_size = len(file_content)
    
    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail="File is too large. Maximum size is 5MB."
        )

    # 3. Process Data and Extract Insights
    try:
        insights = process_sales_data(file_content, file_ext)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )

    # 4. Generate AI Summary
    ai_summary = generate_sales_summary(insights)

    # 5. Send Email
    email_sent = send_sales_summary_email(email, ai_summary)

    return {
        "message": "File processed and summary sent" if email_sent else "File processed but email failed",
        "filename": file.filename,
        "insights": insights,
        "ai_summary": ai_summary,
        "email_sent": email_sent
    }
