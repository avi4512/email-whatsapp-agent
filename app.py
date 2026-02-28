from flask import Flask
import os
import imaplib
import email
from twilio.rest import Client

app = Flask(__name__)

EMAIL = os.environ.get("EMAIL")
PASSWORD = os.environ.get("PASSWORD")
TWILIO_SID = os.environ.get("TWILIO_SID")
TWILIO_AUTH = os.environ.get("TWILIO_AUTH")
WHATSAPP_TO = os.environ.get("WHATSAPP_TO")

client = Client(TWILIO_SID, TWILIO_AUTH)


def check_email():
    try:
        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(EMAIL, PASSWORD)
        mail.select("inbox")

        status, messages = mail.search(None, 'UNSEEN')

        for num in messages[0].split():
            status, data = mail.fetch(num, "(RFC822)")
            msg = email.message_from_bytes(data[0][1])

            sender = msg["From"]
            subject = msg["Subject"]

            message_text = f"📩 New Email!\n\nFrom: {sender}\nSubject: {subject}"

            client.messages.create(
                from_='whatsapp:+14155238886',
                body=message_text,
                to=f'whatsapp:{WHATSAPP_TO}'
            )

        mail.logout()
        return "Email checked successfully"

    except Exception as e:
        print("ERROR:", str(e))
        return f"Error occurred: {str(e)}"


@app.route("/")
def home():
    result = check_email()
    return f"✅ Agent Running<br><br>{result}"