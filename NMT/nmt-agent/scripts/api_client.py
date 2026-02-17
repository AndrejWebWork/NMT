"""API Client Example"""
import requests

API_URL = "http://localhost:8000"

def translate(text, target_lang, source_lang=None):
    response = requests.post(
        f"{API_URL}/translate",
        json={
            "text": text,
            "target_lang": target_lang,
            "source_lang": source_lang
        }
    )
    return response.json()

def detect_language(text):
    response = requests.get(
        f"{API_URL}/detect",
        params={"text": text}
    )
    return response.json()

if __name__ == "__main__":
    result = translate("Hello world", "es")
    print(f"Translation: {result['translation']}")
    print(f"Cost: $0.00")
