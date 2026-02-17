from transformers import MarianMTModel, MarianTokenizer

models = [
    "Helsinki-NLP/opus-mt-en-es",
    "Helsinki-NLP/opus-mt-es-en",
    "Helsinki-NLP/opus-mt-en-fr",
    "Helsinki-NLP/opus-mt-fr-en",
]

for model_name in models:
    print(f"Downloading {model_name}...")
    MarianMTModel.from_pretrained(model_name)
    MarianTokenizer.from_pretrained(model_name)
    print(f"✓ {model_name}")

print("\nAll models downloaded. Cost: $0.00")
