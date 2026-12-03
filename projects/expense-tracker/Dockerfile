FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app
COPY projects/expense-tracker/requirements.txt ./requirements.txt
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY projects/expense-tracker/ ./expense-tracker/
WORKDIR /app/expense-tracker

ENV DATABASE_URL=sqlite:////data/expense_tracker.sqlite3
EXPOSE 8000

CMD ["python", "manage.py", "serve", "--host", "0.0.0.0", "--port", "8000"]
