# =========================
# Base Image
# =========================
FROM python:3.10-slim

# =========================
# Set working directory
# =========================
WORKDIR /app

# =========================
# Install system dependencies
# =========================
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# =========================
# Copy requirements
# =========================
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# =========================
# Copy application code
# =========================
COPY api/ api/
COPY src/ src/
COPY models/ models/
COPY monitoring/ monitoring/

# =========================
# Expose port
# =========================
EXPOSE 8000

# =========================
# Run FastAPI
# =========================
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
