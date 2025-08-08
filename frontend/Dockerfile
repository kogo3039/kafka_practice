# --- Stage 1: Build the React Application ---
FROM node:18-alpine AS builder

# 작업 디렉토리 설정
WORKDIR /app

# 빌드 최적화를 위해 package.json과 package-lock.json만 먼저 복사
COPY package*.json ./

# NODE_ENV를 production으로 설정 (빌드 시 불필요한 devDependencies 설치 방지)
ENV NODE_ENV=production

# 의존성 설치
RUN npm ci --only=production

# 애플리케이션 소스 코드 복사
COPY . .

# 환경변수 기반 빌드 (docker-compose에서 REACT_APP_BACKEND_URL 주입 가능)
ARG REACT_APP_BACKEND_URL
ENV REACT_APP_BACKEND_URL=$REACT_APP_BACKEND_URL

# React 앱 빌드
RUN npm run build

# --- Stage 2: Serve the Static Files with Nginx ---
FROM nginx:stable-alpine

# Nginx 설정 파일 복사 (필요 시 커스터마이징 가능)
# COPY nginx.conf /etc/nginx/conf.d/default.conf

# 빌드 결과물 복사
COPY --from=builder /app/build /usr/share/nginx/html

# 80번 포트 노출
EXPOSE 80

# Nginx 실행
CMD ["nginx", "-g", "daemon off;"]
