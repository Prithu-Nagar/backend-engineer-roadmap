# Build from repository root:
# docker build -f projects/rate-limiter/Dockerfile -t rate-limiter .
# Run (offline demo): docker run --rm rate-limiter
# Run (with Redis): docker run --rm -e REDIS_URL=redis://redis:6379/0 rate-limiter python api_demo.py

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app/projects/rate-limiter

COPY projects/rate-limiter/requirements.txt /app/requirements.txt
COPY projects/rate-limiter/requirements-redis.txt /app/requirements-redis.txt
RUN python -m pip install --no-cache-dir -r /app/requirements.txt && \
    python -m pip install --no-cache-dir -r /app/requirements-redis.txt

COPY projects/rate-limiter /app/projects/rate-limiter

# Default command runs the offline demo (in-memory token bucket)
CMD ["python", "demo.py"]