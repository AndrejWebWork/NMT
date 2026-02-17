"""Evaluation script"""
import sys
sys.path.append("../src")
from evaluation.metrics import NMTEvaluator
from models.marian_model import MarianTranslator

model = MarianTranslator("Helsinki-NLP/opus-mt-en-es")
evaluator = NMTEvaluator()

test_data = [
    {"source": "Hello world", "target": "Hola mundo"},
    {"source": "Good morning", "target": "Buenos días"}
]

results = evaluator.evaluate_model(model, test_data)
print(f"Results: {results}")
