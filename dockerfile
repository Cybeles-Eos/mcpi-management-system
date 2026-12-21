FROM node:22-slim AS frontend
WORKDIR /src
COPY package*.json tsconfig.board.json ./
COPY frontend ./frontend
RUN npm ci && npx tsc -p tsconfig.board.json

FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
COPY --from=frontend /src/tracker/static/tracker/board.js tracker/static/tracker/board.js
RUN SECRET_KEY=x DB_NAME=x DB_USER=x DB_PASSWORD=x python manage.py collectstatic --noinput
CMD ["gunicorn", "mysite.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]