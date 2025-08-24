FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN apt-get update && apt-get install -y tesseract-ocr && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir -r requirements.txt
COPY ./app /app
# COPY .env .env
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

