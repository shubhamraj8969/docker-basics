# Dockerfile
FROM python:3.10-slim

# Install system deps needed for some transformers wheels & sentencepiece
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential gcc git curl ca-certificates libsndfile1 \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --upgrade pip \
 && pip install --no-cache-dir -r requirements.txt

# Copy app
COPY main.py .
COPY app app

# Expose port and run uvicorn
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
