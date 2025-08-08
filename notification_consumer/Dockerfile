FROM python:3.9-slim

WORKDIR /app

COPY notification_consumer.py .

# Kafka + 이메일 관련 라이브러리 설치
RUN pip install kafka-python

# 실행 명령어
CMD ["python", "notification_consumer.py"]
