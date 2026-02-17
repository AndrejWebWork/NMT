from transformers import MT5ForConditionalGeneration, MT5Tokenizer
import torch
from typing import List


class MT5Translator:
    def __init__(self, model_name="google/mt5-small", device="cpu"):
        self.device = device
        self.model = MT5ForConditionalGeneration.from_pretrained(model_name).to(device)
        self.tokenizer = MT5Tokenizer.from_pretrained(model_name)
        self.model.eval()
    
    def translate(self, texts: List[str], src_lang: str, tgt_lang: str, max_length=512) -> List[str]:
        prefixed = [f"translate {src_lang} to {tgt_lang}: {text}" for text in texts]
        inputs = self.tokenizer(prefixed, return_tensors="pt", padding=True, truncation=True, max_length=max_length)
        inputs = {k: v.to(self.device) for k, v in inputs.items()}
        with torch.no_grad():
            outputs = self.model.generate(**inputs, max_length=max_length)
        return self.tokenizer.batch_decode(outputs, skip_special_tokens=True)
