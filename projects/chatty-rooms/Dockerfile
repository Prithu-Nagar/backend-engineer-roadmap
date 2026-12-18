# Build from repository root:
# docker build -f projects/chatty-rooms/Dockerfile -t chatty-rooms .
# Run: docker run --rm -p 5000:5000 chatty-rooms

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app/projects/chatty-rooms

COPY projects/chatty-rooms/requirements.txt /app/requirements.txt
COPY projects/chatty-rooms/requirements-dev.txt /app/requirements-dev.txt
RUN python -m pip install --no-cache-dir -r /app/requirements-dev.txt

COPY projects/chatty-rooms /app/projects/chatty-rooms

EXPOSE 5000

# Note: This runs the Flask development server. For production, use gunicorn with a WebSocket worker.
CMD ["sh", "-c", "python -c 'from app import create_app; create_app().run(host=\"0.0.0.0\", port=5000, debug=False)'"]