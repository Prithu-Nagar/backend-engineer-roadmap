# Build from repository root:
# docker build -f projects/rag-agent-prototype/Dockerfile -t rag-agent-prototype .
# Run (offline demo): docker run --rm rag-agent-prototype
# Run (with OpenAI): docker run --rm -e OPENAI_API_KEY=$OPENAI_API_KEY rag-agent-prototype

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app/projects/rag-agent-prototype

COPY projects/rag-agent-prototype/requirements.txt /app/requirements.txt
RUN python -m pip install --no-cache-dir -r /app/requirements.txt

COPY projects/rag-agent-prototype /app/projects/rag-agent-prototype

# Default command runs the offline demo (hashing embeddings)
CMD ["python", "demo.py"]