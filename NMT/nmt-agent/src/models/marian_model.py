from transformers import MarianMTModel, MarianTokenizer
import torch
from typing import List


class MarianTranslator:
    def __init__(self, model_name: str, device="cpu"):
        self.device = device
        self.model_name = model_name
        self.model = MarianMTModel.from_pretrained(model_name).to(device)
        self.tokenizer = MarianTokenizer.from_pretrained(model_name)
        self.model.eval()
    
    @staticmethod
    def get_model_name(src_lang: str, tgt_lang: str) -> str:
        return f"Helsinki-NLP/opus-mt-{src_lang}-{tgt_lang}"
    
    def translate(self, texts: List[str], max_length=512, num_beams=4) -> List[str]:
        inputs = self.tokenizer(texts, return_tensors="pt", padding=True, truncation=True, max_length=max_length)
        inputs = {k: v.to(self.device) for k, v in inputs.items()}
        with torch.no_grad():
            outputs = self.model.generate(**inputs, max_length=max_length, num_beams=num_beams)
        return self.tokenizer.batch_decode(outputs, skip_special_tokens=True)
    
    def translate_single(self, text: str) -> str:
        return self.translate([text])[0]
