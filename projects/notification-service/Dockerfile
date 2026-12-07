# Build from repository root:
# docker build -f projects/notification-service/Dockerfile -t notification-service .
# Run: docker run --rm -p 5000:5000 notification-service

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app/projects/notification-service

COPY projects/notification-service/requirements.txt /app/requirements.txt
COPY projects/notification-service/requirements-dev.txt /app/requirements-dev.txt
RUN python -m pip install --no-cache-dir -r /app/requirements-dev.txt

COPY projects/notification-service /app/projects/notification-service

EXPOSE 5000

CMD ["sh", "-c", "python -c 'from app import create_app; create_app().run(host=\"0.0.0.0\", port=5000, debug=False)'"]