FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y build-essential wget && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY configs/ ./configs/

RUN python -c "from transformers import MarianMTModel, MarianTokenizer; MarianMTModel.from_pretrained('Helsinki-NLP/opus-mt-en-es'); MarianTokenizer.from_pretrained('Helsinki-NLP/opus-mt-en-es')"

EXPOSE 8000

CMD ["python", "src/deployment/api_server.py"]
