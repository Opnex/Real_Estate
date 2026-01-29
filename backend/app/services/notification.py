import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

# NOTE: In a real production app, use environment variables for these!
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your_email@gmail.com"  # User needs to fill this
SENDER_PASSWORD = "your_app_password"  # User needs to fill this

def send_booking_email(booking_data, property_title, recipient_email="thomasopeyemi1@gmail.com"):
    """
    Sends an email notification to the admin about a new booking (Simulated).
    """
    subject = f"🔔 New Inspection Request: {property_title}"
    
    body = f"""
    New Inspection Request!
    
    Property: {property_title}
    
    Client Details:
    Name: {booking_data['full_name']}
    Email: {booking_data['email']}
    Phone: {booking_data['phone']}
    requested Date: {booking_data['inspection_date']}
    
    Please log in to the Admin Dashboard to Approve or Reschedule.
    """

    print("="*50)
    print(f"📧 [MOCK EMAIL] To: {recipient_email}")
    print(f"Subject: {subject}")
    print(body)
    print("="*50)
    
    # UNCOMMENT THE BELOW BLOCK TO ACTUALLY SEND EMAILS (Requires SMTP Config)
    """
    try:
        msg = MIMEMultipart()
        msg['From'] = SENDER_EMAIL
        msg['To'] = recipient_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        text = msg.as_string()
        server.sendmail(SENDER_EMAIL, recipient_email, text)
        server.quit()
        print("✅ Email sent successfully")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
    """
