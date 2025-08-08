from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from kafka import KafkaProducer, errors as kafka_errors
import json
import os

from .models import Base, Order, engine, SessionLocal
from . import schemas

Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = [
    "http://localhost:3000",
    "http://52.79.239.236:3000",
    "https://your-domain.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

KAFKA_BROKERS = os.environ.get('KAFKA_BROKERS', 'localhost:9092').split(',')

try:
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BROKERS,
        value_serializer=lambda v: json.dumps(v).encode('utf-8'),
        retries=5  # 재시도 옵션 추가
    )
except kafka_errors.NoBrokersAvailable:
    print("Kafka 브로커에 연결할 수 없습니다. 브로커 주소 및 상태를 확인하세요.")
    producer = None

KAFKA_TOPIC = 'order_events'

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/orders/", response_model=schemas.OrderResponse)
def create_order(order_data: schemas.OrderCreate, db: Session = Depends(get_db)):
    db_order = Order(user_id=order_data.user_id, item=order_data.item)
    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    order_event = {
        'order_id': db_order.id,
        'user_id': db_order.user_id,
        'item': db_order.item,
        'timestamp': str(db_order.created_at)
    }

    if producer:
        try:
            producer.send(KAFKA_TOPIC, order_event)
            producer.flush()  # 메시지 전송 보장
        except Exception as e:
            print(f"Kafka 메시지 전송 실패: {e}")
            # 필요시 HTTPException으로 오류 응답 가능

    return db_order
