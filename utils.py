
import smtplib
from email.message import EmailMessage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv
import bcrypt

load_dotenv()

SENDER_EMAIL = os.getenv('SENDER_EMAIL')
SENDER_PASSKEY = os.getenv('SENDER_PASSKEY')
PORT = 587
SMTP_SERVER = "smtp.gmail.com"


def sendEmail(to_email: str, subject: str, body: str):

    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    print(1)

    try:
        print(11)
        print(to_email)

        server = smtplib.SMTP(SMTP_SERVER, PORT, timeout=30)
        print("1. SMTP connection successful")

        server.starttls()
        print("2. TLS started successfully")

        print("Email:", SENDER_EMAIL)
        print("Passkey loaded:", bool(SENDER_PASSKEY))
        print("Passkey length:", len(SENDER_PASSKEY) if SENDER_PASSKEY else 0)

        server.login(SENDER_EMAIL, SENDER_PASSKEY)
        print("3. Gmail login successful")

        server.sendmail(SENDER_EMAIL, to_email, msg.as_string())
        print("4. Email sent successfully")

        server.quit()

        return True, "Email Send"

    except Exception as e:
        print("Email Error:", e)
        return False, f"Something wrong in email sending: {e}"

# generate hash password
def generateHashPassword(password:str):
    hash_password = bcrypt.hashpw(password=password.encode('utf-8'),
                                  salt=bcrypt.gensalt(4)
                                  )
    return hash_password

# verify hash password

def verifyHashPassword(user_password: str, hash_password):
    if isinstance(hash_password, str):
        hash_password = hash_password.encode('utf-8')

    status = bcrypt.checkpw(
        user_password.encode('utf-8'),
        hash_password
    )

    return status
