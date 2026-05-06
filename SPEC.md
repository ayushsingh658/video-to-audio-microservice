# Video to Audio Microservices - Specification

## Architecture

```
┌─────────────┐     gRPC      ┌─────────────────────┐
│   Client    │ ─────────────► │    API Gateway      │
│  (REST)     │               │   (Port 8000)      │
└─────────────┘               └─────────┬─────────┘
                                        │ gRPC
                              ┌─────────▼─────────┐
                              │  Video Processor  │
                              │   (Port 50051)     │
                              └───────────────────┘
```

## Services

1. **API Gateway**: REST API receiving video uploads, communicates with Video Processor via gRPC
2. **Video Processor**: Handles video-to-audio conversion using ffmpeg

## Communication

- Client → API Gateway: REST (HTTP/1.1)
- API Gateway → Video Processor: gRPC

## Endpoints

- `POST /convert` - Upload video, returns job_id
- `GET /status/{job_id}` - Get conversion status

## Kubernetes Deployment

- HPA for scalability
- Resources defined for efficient utilization