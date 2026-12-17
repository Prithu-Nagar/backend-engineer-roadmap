# Build from repository root:
# docker build -f projects/chat-application/Dockerfile -t chat-application .
# Run: docker run --rm -p 5000:5000 chat-application

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app/projects/chat-application

COPY projects/chat-application/requirements.txt /app/requirements.txt
COPY projects/chat-application/requirements-dev.txt /app/requirements-dev.txt
RUN python -m pip install --no-cache-dir -r /app/requirements-dev.txt

COPY projects/chat-application /app/projects/chat-application

EXPOSE 5000

# Note: This runs the Flask development server. For production, use gunicorn with a WebSocket worker.
CMD ["sh", "-c", "python -c 'from app import create_app; create_app().run(host=\"0.0.0.0\", port=5000, debug=False)'"]