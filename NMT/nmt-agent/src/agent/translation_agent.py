from typing import Dict, Optional, List
from .language_detector import LanguageDetector
import logging


class TranslationAgent:
    def __init__(self, models: Dict[str, any], detector: LanguageDetector = None):
        self.models = models
        self.detector = detector or LanguageDetector()
        self.translation_cache = {}
        self.logger = logging.getLogger(__name__)
    
    def detect_language(self, text: str) -> Dict[str, any]:
        lang, confidence = self.detector.detect(text)
        return {"language": lang, "confidence": confidence, "detected": True}
    
    def select_model(self, src_lang: str, tgt_lang: str) -> Optional[str]:
        lang_pair = f"{src_lang}-{tgt_lang}"
        if f"marian_{lang_pair}" in self.models:
            return f"marian_{lang_pair}"
        elif "mbart" in self.models:
            return "mbart"
        elif "mt5" in self.models:
            return "mt5"
        return None
    
    def translate(self, text: str, target_lang: str, source_lang: Optional[str] = None, use_cache=True) -> Dict[str, any]:
        if source_lang is None:
            detection = self.detect_language(text)
            source_lang = detection["language"]
            lang_confidence = detection["confidence"]
        else:
            lang_confidence = 1.0
        
        cache_key = (text, source_lang, target_lang)
        if use_cache and cache_key in self.translation_cache:
            return self.translation_cache[cache_key]
        
        model_name = self.select_model(source_lang, target_lang)
        if model_name is None:
            return {"error": f"No model for {source_lang}->{target_lang}", "source_lang": source_lang, "target_lang": target_lang}
        
        model = self.models[model_name]
        try:
            if "marian" in model_name:
                translation = model.translate_single(text)
            else:
                translation = model.translate([text], source_lang, target_lang)[0]
            
            result = {
                "translation": translation,
                "source_lang": source_lang,
                "target_lang": target_lang,
                "model_used": model_name,
                "confidence": lang_confidence,
                "metadata": {"source_length": len(text.split()), "target_length": len(translation.split())}
            }
            if use_cache:
                self.translation_cache[cache_key] = result
            return result
        except Exception as e:
            self.logger.error(f"Translation error: {e}")
            return {"error": str(e), "source_lang": source_lang, "target_lang": target_lang}
    
    def batch_translate(self, texts: List[str], target_lang: str, source_lang: Optional[str] = None) -> List[Dict[str, any]]:
        return [self.translate(text, target_lang, source_lang) for text in texts]
