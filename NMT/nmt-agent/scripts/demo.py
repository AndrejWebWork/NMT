"""Demo script"""
import sys
sys.path.append("../src")
from models.marian_model import MarianTranslator
from agent.language_detector import LanguageDetector
from agent.translation_agent import TranslationAgent

print("Loading models...")
detector = LanguageDetector()
models = {
    "marian_en-es": MarianTranslator("Helsinki-NLP/opus-mt-en-es"),
    "marian_es-en": MarianTranslator("Helsinki-NLP/opus-mt-es-en"),
}

agent = TranslationAgent(models, detector)

print("\nDemo: Low-Resource NMT Agent")
print("=" * 50)

test_texts = [
    ("Hello, how are you?", "es"),
    ("Hola, ¿cómo estás?", "en"),
    ("Good morning", "es"),
]

for text, target in test_texts:
    result = agent.translate(text, target)
    print(f"\nSource: {text}")
    print(f"Target: {result['translation']}")
    print(f"Detected: {result['source_lang']} -> {result['target_lang']}")
    print(f"Model: {result['model_used']}")
    print(f"Confidence: {result['confidence']:.2f}")

print("\n" + "=" * 50)
print("Total Cost: $0.00")
