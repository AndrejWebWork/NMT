"""Bias Detection and Mitigation for NMT"""
from typing import List, Dict, Tuple
import re


class GenderBiasDetector:
    """Detect gender bias in translations"""
    
    GENDERED_PAIRS = {
        "en": {
            "male": ["he", "him", "his", "man", "men", "boy", "father", "brother", "son"],
            "female": ["she", "her", "hers", "woman", "women", "girl", "mother", "sister", "daughter"]
        },
        "es": {
            "male": ["él", "hombre", "hombres", "niño", "padre", "hermano", "hijo"],
            "female": ["ella", "mujer", "mujeres", "niña", "madre", "hermana", "hija"]
        }
    }
    
    def detect_gender_bias(self, source: str, target: str, src_lang="en", tgt_lang="es") -> Dict:
        """Detect if gender was incorrectly assigned"""
        src_male = sum(1 for w in self.GENDERED_PAIRS.get(src_lang, {}).get("male", []) if w in source.lower())
        src_female = sum(1 for w in self.GENDERED_PAIRS.get(src_lang, {}).get("female", []) if w in source.lower())
        
        tgt_male = sum(1 for w in self.GENDERED_PAIRS.get(tgt_lang, {}).get("male", []) if w in target.lower())
        tgt_female = sum(1 for w in self.GENDERED_PAIRS.get(tgt_lang, {}).get("female", []) if w in target.lower())
        
        bias_detected = False
        if src_male > 0 and src_female == 0 and tgt_female > tgt_male:
            bias_detected = True
        elif src_female > 0 and src_male == 0 and tgt_male > tgt_female:
            bias_detected = True
        
        return {
            "bias_detected": bias_detected,
            "source_gender": "male" if src_male > src_female else "female" if src_female > src_male else "neutral",
            "target_gender": "male" if tgt_male > tgt_female else "female" if tgt_female > tgt_male else "neutral"
        }


class DataBalancer:
    """Balance training data to reduce bias"""
    
    @staticmethod
    def balance_by_gender(data: List[Dict], detector: GenderBiasDetector) -> List[Dict]:
        """Balance dataset by gender representation"""
        male_examples = []
        female_examples = []
        neutral_examples = []
        
        for item in data:
            result = detector.detect_gender_bias(item["source"], item["target"])
            gender = result["source_gender"]
            
            if gender == "male":
                male_examples.append(item)
            elif gender == "female":
                female_examples.append(item)
            else:
                neutral_examples.append(item)
        
        min_count = min(len(male_examples), len(female_examples))
        balanced = male_examples[:min_count] + female_examples[:min_count] + neutral_examples
        
        print(f"Balanced: {len(data)} -> {len(balanced)} (M:{min_count}, F:{min_count}, N:{len(neutral_examples)})")
        return balanced


class BiasEvaluator:
    """Evaluate bias in model outputs"""
    
    def __init__(self):
        self.gender_detector = GenderBiasDetector()
    
    def evaluate_bias(self, sources: List[str], targets: List[str]) -> Dict:
        """Evaluate bias across batch"""
        bias_count = 0
        total = len(sources)
        
        for src, tgt in zip(sources, targets):
            result = self.gender_detector.detect_gender_bias(src, tgt)
            if result["bias_detected"]:
                bias_count += 1
        
        return {
            "bias_rate": bias_count / total if total > 0 else 0,
            "biased_samples": bias_count,
            "total_samples": total
        }
