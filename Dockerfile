FROM node:20-slim AS frontend-builder
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

FROM python:3.12-slim
LABEL org.opencontainers.image.title="PharmaPolySCOPE" \
      org.opencontainers.image.description="Drug- and polymer-agnostic computational screening platform for amorphous solid dispersions (ASDs)" \
      org.opencontainers.image.authors="Tushar Mathapati <https://orcid.org/0009-0001-8566-7589>" \
      org.opencontainers.image.source="https://github.com/Tushar-470/PharmaPolySCOPE" \
      org.opencontainers.image.licenses="MIT"

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src:/app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libxrender1 libxext6 libexpat1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt requirements-web.txt pyproject.toml README.md ./
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt -r requirements-web.txt

COPY src/ ./src/
COPY backend/ ./backend/
COPY config/ ./config/
COPY data/ ./data/
COPY start_app.py ./
COPY --from=frontend-builder /app/frontend/dist ./frontend/dist

RUN pip install --no-cache-dir --no-deps -e .

EXPOSE 8000
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
