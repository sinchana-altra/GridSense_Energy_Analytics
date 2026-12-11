
import os
import smtplib
from pathlib import Path
from email.message import EmailMessage

import pandas as pd
from dotenv import load_dotenv


# 1. Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_DIR / ".env"
ALERTS_FILE = PROJECT_DIR / "automation" / "outputs" / "grid_alerts.csv"


# 2. Load .env file
load_dotenv(ENV_FILE, override=True)

sender_email = os.getenv("EMAIL_SENDER", "").strip()
sender_password = os.getenv("EMAIL_PASSWORD", "").replace(" ", "").strip()
receiver_email = os.getenv("EMAIL_RECEIVER", "").strip()

print("Checking email configuration...")
print("Sender configured:", bool(sender_email))
print("Password configured:", bool(sender_password))
print("Receiver configured:", bool(receiver_email))

if not sender_email or not sender_password or not receiver_email:
    print("Email configuration is incomplete.")
    raise SystemExit(1)


# 3. Check alerts file
if not ALERTS_FILE.exists():
    print("Alert file not found:", ALERTS_FILE)
    raise SystemExit(1)

alerts = pd.read_csv(ALERTS_FILE)

if alerts.empty:
    print("No alerts available to send.")
    raise SystemExit(0)


# 4. Prepare email content
email_body = f"""
Hello Grid Operations Team,

GridSense Energy Analytics has generated {len(alerts)} alerts.

Please review the alerts below:

"""

for index, alert in alerts.iterrows():
    email_body += f"""
Alert {index + 1}
-------------------------
Type: {alert.get('alert_type', 'N/A')}
Message: {alert.get('message', 'N/A')}
Severity: {alert.get('severity', 'N/A')}
Owner: {alert.get('owner', 'N/A')}
Status: {alert.get('status', 'N/A')}

"""

email_body += """
Regards,
GridSense Energy Analytics System
"""


# 5. Create email message
message = EmailMessage()
message["Subject"] = "GridSense - Energy Analytics Alerts"
message["From"] = sender_email
message["To"] = receiver_email
message.set_content(email_body)


# 6. Send email through Gmail SSL
try:
    print("Connecting to Gmail...")

    server = smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
        timeout=60
    )

    print("SSL connection established.")

    print("Testing Gmail server...")
    server.ehlo()
    print("Gmail server responded.")

    print("Authenticating Gmail account...")
    server.login(sender_email, sender_password)
    print("Gmail authentication successful.")

    print("Sending email...")
    server.send_message(message)
    print("Email notification sent successfully!")

    server.quit()

except Exception as error:
    print("Email notification failed.")
    print("Error type:", type(error).__name__)
    print("Error details:", error)