from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import uvicorn
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.translation_agent import TranslationAgent
from agent.language_detector import LanguageDetector
from models.marian_model import MarianTranslator

app = FastAPI(title="Low-Resource NMT Agent API", description="Free, open-source Neural Machine Translation API", version="1.0.0")

class TranslationRequest(BaseModel):
    text: str
    target_lang: str
    source_lang: Optional[str] = None

class TranslationResponse(BaseModel):
    translation: str
    source_lang: str
    target_lang: str
    model_used: str
    confidence: float

class BatchTranslationRequest(BaseModel):
    texts: List[str]
    target_lang: str
    source_lang: Optional[str] = None

agent = None

def get_agent():
    global agent
    if agent is None:
        detector = LanguageDetector()
        models = {
            "marian_en-es": MarianTranslator("Helsinki-NLP/opus-mt-en-es"),
            "marian_es-en": MarianTranslator("Helsinki-NLP/opus-mt-es-en"),
        }
        agent = TranslationAgent(models, detector)
    return agent

@app.get("/")
def root():
    return {"status": "online", "service": "Low-Resource NMT Agent", "version": "1.0.0", "cost": "$0.00"}

@app.post("/translate", response_model=TranslationResponse)
def translate(request: TranslationRequest):
    agent = get_agent()
    result = agent.translate(text=request.text, target_lang=request.target_lang, source_lang=request.source_lang)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result

@app.post("/batch-translate")
def batch_translate(request: BatchTranslationRequest):
    agent = get_agent()
    results = agent.batch_translate(texts=request.texts, target_lang=request.target_lang, source_lang=request.source_lang)
    return {"translations": results}

@app.get("/detect")
def detect_language(text: str):
    agent = get_agent()
    return agent.detect_language(text)

@app.get("/supported-languages")
def supported_languages():
    return {"language_pairs": [{"source": "en", "target": "es"}, {"source": "es", "target": "en"}], "note": "Add more models to support additional language pairs"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
