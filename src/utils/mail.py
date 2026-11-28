from fastapi_mail import FastMail,MessageSchema,ConnectionConfig,MessageType
from pydantic import EmailStr,BaseModel
from typing import List

conf=ConnectionConfig(
    MAIL_USERNAME="kumarrohit23502@gmail.com",
    MAIL_PASSWORD="nwys tvfa yncd bgij",
    MAIL_FROM="kumarrohit23502@gmail.com",
    MAIL_PORT="587",
    MAIL_SERVER="smtp.gmail.com",
    MAIL_FROM_NAME="Rohit Kr.",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True
    
)

async def send_email(emails:List[str]):
    html=""" <p>Hi,Thanks for registration in Task Management App.</p> """
    message=MessageSchema(
        subject="Registration Confirmation",
        recipients=emails,
        body=html,
        subtype=MessageType.html        
    )
    fm=FastMail(conf)
    await fm.send_message(message)
    print({"Message":"email has been sent"})
    return {'message':'email has been sent'}
    