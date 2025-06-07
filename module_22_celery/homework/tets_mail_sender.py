import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, List
from db_models import session, Receiver
import os
from config import SMTP_USER, SMTP_PASSWORD

# Настройки SMTP-сервера (для Gmail)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587  # Для TLS

# EMAIL = os.getenv('EMAIL')
# PASSWORD = os.getenv('PASSWORD')
EMAIL = SMTP_USER
PASSWORD = SMTP_PASSWORD

def get_active_subscribes() -> List[str]:
    rec_list = []
    query = session.query(Receiver).filter(Receiver.subscribe == True).all()
    print(query)
    for receiver_data in query:
        rec_list.append(receiver_data[1])
    return rec_list


# Создаем сообщение

def send_message(receiver, body_msg):
    msg = MIMEMultipart()
    msg["From"] = EMAIL
    msg["To"] = receiver
    msg["Subject"] = "Тема письма ДЗ модуль 22!"

    # Текст письма
    body = body_msg
    msg.attach(MIMEText(body, "plain"))
# Подключаемся к SMTP-серверу и отправляем
    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()  # Включаем шифрование TLS
            server.login(EMAIL, PASSWORD)
            server.send_message(msg)
        print("Письмо успешно отправлено!")
    except Exception as e:
        print(f"Ошибка при отправке: {e}")


if __name__ == '__main__':
    ...