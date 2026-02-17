import re
import unicodedata
from typing import List, Dict, Tuple
import random


class DataPreprocessor:
    def __init__(self, max_length=512, min_length=1, remove_duplicates=True):
        self.max_length = max_length
        self.min_length = min_length
        self.remove_duplicates = remove_duplicates
    
    def normalize_text(self, text: str) -> str:
        text = unicodedata.normalize("NFKC", text)
        text = re.sub(r'\s+', ' ', text).strip()
        text = text.replace('"', '"').replace('"', '"')
        text = text.replace(''', "'").replace(''', "'")
        return text
    
    def clean_pair(self, src: str, tgt: str) -> Tuple[str, str]:
        return self.normalize_text(src), self.normalize_text(tgt)
    
    def is_valid_pair(self, src: str, tgt: str) -> bool:
        if len(src.split()) < self.min_length or len(tgt.split()) < self.min_length:
            return False
        if len(src.split()) > self.max_length or len(tgt.split()) > self.max_length:
            return False
        ratio = len(src.split()) / max(len(tgt.split()), 1)
        if ratio > 3 or ratio < 0.33:
            return False
        return bool(src.strip() and tgt.strip())
    
    def deduplicate(self, data: List[Dict]) -> List[Dict]:
        seen = set()
        unique = []
        for item in data:
            key = (item["source"], item["target"])
            if key not in seen:
                seen.add(key)
                unique.append(item)
        return unique
    
    def process_dataset(self, data: List[Dict]) -> List[Dict]:
        processed = []
        for item in data:
            src, tgt = self.clean_pair(item["source"], item["target"])
            if self.is_valid_pair(src, tgt):
                processed.append({
                    "source": src, "target": tgt,
                    "source_lang": item.get("source_lang", ""),
                    "target_lang": item.get("target_lang", "")
                })
        if self.remove_duplicates:
            processed = self.deduplicate(processed)
        print(f"Processed: {len(data)} -> {len(processed)} pairs")
        return processed


class DataAugmenter:
    def __init__(self, seed=42):
        random.seed(seed)
    
    def word_dropout(self, text: str, dropout_rate=0.1) -> str:
        words = text.split()
        kept = [w for w in words if random.random() > dropout_rate]
        return " ".join(kept) if kept else text
    
    def add_noise(self, text: str, noise_rate=0.05) -> str:
        chars = list(text)
        for i in range(len(chars)):
            if random.random() < noise_rate and i < len(chars) - 1:
                chars[i], chars[i+1] = chars[i+1], chars[i]
        return "".join(chars)
    
    def augment_dataset(self, data: List[Dict], augmentation_factor=2) -> List[Dict]:
        augmented = list(data)
        for _ in range(augmentation_factor - 1):
            for item in data:
                augmented.append({
                    "source": self.word_dropout(item["source"]),
                    "target": item["target"],
                    "source_lang": item["source_lang"],
                    "target_lang": item["target_lang"]
                })
        return augmented
