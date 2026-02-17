"""Unit tests for translation"""
import pytest
import sys
sys.path.append("../src")

def test_marian_translation():
    from models.marian_model import MarianTranslator
    model = MarianTranslator("Helsinki-NLP/opus-mt-en-es")
    result = model.translate_single("Hello world")
    assert isinstance(result, str)
    assert len(result) > 0

def test_language_detection():
    from agent.language_detector import LanguageDetector
    detector = LanguageDetector()
    lang, conf = detector.detect("Hello world")
    assert lang == "en"
    assert conf > 0.5
