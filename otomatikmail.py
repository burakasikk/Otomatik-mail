import pandas as pd
import smtplib
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

FILE_PATH = "C:/Users/burak/OneDrive/Belgeler/otomatikmail/firmalar.xlsx"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "xxx"
SENDER_PASSWORD = "xxx"

df = pd.read_excel(FILE_PATH)

server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
server.starttls()
server.login(SENDER_EMAIL, SENDER_PASSWORD)

df.columns = ["ülke", "telefon", "mail", "şirket adı", "site", "tip", "user_name"]
df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

for index, row in df.iterrows():
    recipient_email = row["mail"]
    company_name = row["şirket adı"]
    user_name = row["user_name"]

    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = recipient_email
    msg["Subject"] = "İşbirliği teklifi"

    i = f"""Merhaba {company_name}'nde çalışmakta olan sayın {user_name} , Ben Burak Tuğrul Aşık

Yaptığınız projeleri ilgiyle takip ediyor, sizinle çalışmak için sabırsızlık duyuyoruz 
en kısa sürede görüşmek ve şartları konuşmak dileğiyle       

Bu bir python kodu ile hazırlanmış ve birden fazla kullanıcıya aynı anda otomatik olarak mail gönderen bir koddur.

Saygılarımızla,  
Burak
"""
    msg.attach(MIMEText(i, "plain"))
    server.send_message(msg)
    time.sleep(60)

server.quit()
