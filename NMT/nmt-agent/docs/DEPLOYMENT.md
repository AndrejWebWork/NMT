# Deployment Guide

## Local Deployment

```bash
pip install -r requirements.txt
python scripts/download_models.py
python src/deployment/api_server.py
```

## Docker Deployment

```bash
docker build -t nmt-agent .
docker run -p 8000:8000 nmt-agent
```

## AWS EC2 Free Tier

1. Launch t2.micro instance
2. Install dependencies
3. Run API server
4. Cost: $0.00/month (Free Tier)

## API Usage

```bash
curl -X POST http://localhost:8000/translate \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello", "target_lang": "es"}'
```

## Scaling
- Use model caching
- Batch requests
- Add more language pairs as needed
