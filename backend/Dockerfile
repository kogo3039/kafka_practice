# Python 3.10 slim 이미지 사용 (Debian 기반, 가벼움)
FROM python:3.10-slim

# 환경변수 설정
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/root/.local/bin:$PATH"

# 컨테이너 내 작업 디렉토리
WORKDIR /app

# 빌드 의존성 & psycopg2 등 필요 패키지 설치
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 의존성 파일 복사
COPY ./requirements.txt .

# pip 최신 버전 & 의존성 설치
RUN pip install --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# 애플리케이션 코드 복사
COPY ./app ./app

# FastAPI 실행 포트
EXPOSE 8000

# 기본 실행 명령
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
