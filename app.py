import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

EMAIL_HOST=os.getenv("EMAIL_HOST")
EMAIL_PORT=int(os.getenv("EMAIL_PORT"))
EMAIL_USER=os.getenv("EMAIL_USER")
EMAIL_PASSWORD=os.getenv("EMAIL_PASSWORD")

recipients=[
    "swathikbrm@gmail.com",
    "shireeshanare@gmail.com",
    "nagavarisuneetha@gmail.com",
    "chinthakuntabhavitha@gmail.com",
    "parvathichagalamarry@gmail.com",
    "ashac5425@gmail.com",
    "mithaigirianju@gmail.com"
]

message="""Subject:Greetings from Harshiya

Hello,

This is Harshiya.

I hope you are doing great.
 
chavudukondi baga

Byeeee, meet you soonnnnnn............

Regards
Harshiya(iykyk)
harshiyachgalamarry@gmail.com

"""

server=smtplib.SMTP(EMAIL_HOST,EMAIL_PORT)
server.starttls()

server.login(EMAIL_USER,EMAIL_PASSWORD)

for receiver in recipients:
    server.sendmail(
        EMAIL_USER,
        receiver,
        message
    )
    print(f"Email sent successfully to  {receiver}")


server.quit()
