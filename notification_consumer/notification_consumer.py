import os
from kafka import KafkaConsumer
import json
import time
import smtplib
from email.mime.text import MIMEText

# 환경변수 로드
SMTP_SERVER = os.environ.get('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.environ.get('SMTP_PORT', 587))
SENDER_EMAIL = os.environ.get('SENDER_EMAIL')
SENDER_PASSWORD = os.environ.get('SENDER_PASSWORD')
RECEIVER_EMAIL = os.environ.get('RECEIVER_EMAIL')
KAFKA_BOOTSTRAP_SERVERS = os.environ.get('KAFKA_BOOTSTRAP_SERVERS', 'kafka:9092')

def send_email(subject, body):
    try:
        msg = MIMEText(body)
        msg['Subject'] = subject
        msg['From'] = SENDER_EMAIL
        msg['To'] = RECEIVER_EMAIL

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
        print("-> 이메일 전송 성공!")
    except Exception as e:
        print(f"-> 이메일 전송 실패: {e}")

consumer = KafkaConsumer(
    'order_events',
    bootstrap_servers=[KAFKA_BOOTSTRAP_SERVERS],
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='notification-service-group',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("Waiting for messages from 'order_events' topic...")

for message in consumer:
    order_event = message.value
    order_id = order_event.get('order_id')
    user_id = order_event.get('user_id')
    item = order_event.get('item')

    print(f"--- Received New Order Event ---")
    print(f"Order ID: {order_id}")
    print(f"User ID: {user_id}")
    print(f"Item: {item}")

    email_subject = f"새로운 주문이 접수되었습니다: 주문 ID {order_id}"
    email_body = f"""
    안녕하세요, {user_id}님.
    새로운 주문이 접수되었습니다.

    - 주문 ID: {order_id}
    - 상품: {item}
    - 주문 시각: {order_event.get('timestamp')}

    이용해주셔서 감사합니다.
    """

    send_email(email_subject, email_body)
    time.sleep(1)
