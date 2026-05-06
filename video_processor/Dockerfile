FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*

COPY video_processor/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY proto/ ./proto/
COPY video_processor/ ./video_processor/

ENV PYTHONPATH=/app

EXPOSE 50051

CMD ["python", "-m", "video_processor.server"]