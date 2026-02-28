from flask import Flask, request
import os
from twilio.rest import Client
import base64
import email
import imaplib

app = Flask(__name__)

# Environment Variables
EMAIL = os.environ.get("EMAIL")
PASSWORD = os.environ.get("PASSWORD")
TWILIO_SID = os.environ.get("TWILIO_SID")
TWILIO_AUTH = os.environ.get("TWILIO_AUTH")
WHATSAPP_TO = os.environ.get("WHATSAPP_TO")

client = Client(TWILIO_SID, TWILIO_AUTH)

def check_email():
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

@app.route("/")
def home():
    check_email()
    return "Email to WhatsApp Agent Running!"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)