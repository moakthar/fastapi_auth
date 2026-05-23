from fastapi_mail import FastMail, MessageSchema
from fastapi_mail import ConnectionConfig

from dotenv import load_dotenv

import os

load_dotenv()

conf = ConnectionConfig(

    MAIL_USERNAME=os.getenv("MAIL_USERNAME"),

    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD"),

    MAIL_FROM=os.getenv("MAIL_FROM"),

    MAIL_FROM_NAME="FastAPI Auth System",

    MAIL_PORT=int(os.getenv("MAIL_PORT")),

    MAIL_SERVER=os.getenv("MAIL_SERVER"),

    MAIL_STARTTLS=True,

    MAIL_SSL_TLS=False,

    USE_CREDENTIALS=True,

    VALIDATE_CERTS=True
)


async def send_reset_email(
    email: str,
    token: str
):

    reset_link = f"http://localhost:3000/reset-password/{token}"

    html = f"""
    <h2>Password Reset</h2>

    <p>Click below link to reset password:</p>

    <a href="{reset_link}">
        Reset Password
    </a>
    """

    message = MessageSchema(

        subject="Password Reset",

        recipients=[email],

        body=html,

        subtype="html"
    )

    fm = FastMail(conf)

    await fm.send_message(message)