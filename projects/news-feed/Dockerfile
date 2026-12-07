# Build from repository root:
# docker build -f projects/news-feed/Dockerfile -t news-feed .
# Run: docker run --rm -p 5000:5000 news-feed

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app/projects/news-feed

COPY projects/news-feed/requirements.txt /app/requirements.txt
COPY projects/news-feed/requirements-dev.txt /app/requirements-dev.txt
RUN python -m pip install --no-cache-dir -r /app/requirements-dev.txt

COPY projects/news-feed /app/projects/news-feed

EXPOSE 5000

CMD ["sh", "-c", "python -c 'from app import create_app; create_app().run(host=\"0.0.0.0\", port=5000, debug=False)'"]