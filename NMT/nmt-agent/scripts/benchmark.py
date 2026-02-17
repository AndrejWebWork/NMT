"""Benchmark script for performance testing"""
import time
import sys
sys.path.append("../src")
from models.marian_model import MarianTranslator

model = MarianTranslator("Helsinki-NLP/opus-mt-en-es")

texts = ["Hello world"] * 100

start = time.time()
results = model.translate(texts)
end = time.time()

print(f"Translated {len(texts)} sentences in {end-start:.2f}s")
print(f"Throughput: {len(texts)/(end-start):.2f} sentences/sec")
print(f"Cost: $0.00")
