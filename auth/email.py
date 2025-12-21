from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
import os

conf = ConnectionConfig(
    MAIL_USERNAME=os.getenv("MAIL_USERNAME"),
    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD"),
    MAIL_FROM=os.getenv("MAIL_FROM"),
    MAIL_SERVER="smtp.gmail.com",
    MAIL_PORT=587,
    MAIL_TLS=True,
    MAIL_SSL=False
)

async def send_verify_email(email: str, token: str):
    message = MessageSchema(
        subject="Verify email",
        recipients=[email],
        body=f"http://localhost:8000/auth/verify-email?token={token}"
    )
    fm = FastMail(conf)
    await fm.send_message(message)
