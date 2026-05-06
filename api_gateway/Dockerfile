FROM python:3.11-slim

WORKDIR /app

COPY api_gateway/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY api_gateway/ ./api_gateway/
COPY proto/ ./proto/

ENV PYTHONPATH=/app

EXPOSE 8000

CMD ["python", "-m", "api_gateway.main"]