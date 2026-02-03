import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os

# Email credentials
sender_email = input("")
receiver_email = input("")
password = input("")   # Gmail App Password

# Create message container
message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = "HTML Email with Attachment"

# -------- HTML CONTENT --------
html_content = """
<html>
    <body>
        <h2 style="color:blue;">Hello!</h2>
        <p>This is an <b>HTML Email</b> sent using Python.</p>
        <p>Regards,<br>Python Mail Bot</p>
    </body>
</html>
"""

message.attach(MIMEText(html_content, "html"))

# -------- ATTACHMENT --------
file_path = "sample.pdf"   # Change file path

if os.path.exists(file_path):
    with open(file_path, "rb") as attachment:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(attachment.read())

    encoders.encode_base64(part)
    part.add_header(
        "Content-Disposition",
        f"attachment; filename={os.path.basename(file_path)}",
    )

    message.attach(part)

# -------- SEND EMAIL --------
try:
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, password)

    server.send_message(message)
    print("Email sent successfully")

except Exception as e:
    print("Error:", e)

finally:
    server.quit()
