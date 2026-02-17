from transformers import MBartForConditionalGeneration, MBart50TokenizerFast
import torch
from typing import List


class MBartTranslator:
    LANG_CODE_MAP = {
        "en": "en_XX", "es": "es_XX", "fr": "fr_XX", "de": "de_DE",
        "zh": "zh_CN", "ar": "ar_AR", "hi": "hi_IN", "sw": "sw_KE"
    }
    
    def __init__(self, model_name="facebook/mbart-large-50-many-to-many-mmt", device="cpu"):
        self.device = device
        self.model = MBartForConditionalGeneration.from_pretrained(model_name).to(device)
        self.tokenizer = MBart50TokenizerFast.from_pretrained(model_name)
        self.model.eval()
    
    def translate(self, texts: List[str], src_lang: str, tgt_lang: str, max_length=512) -> List[str]:
        src_code = self.LANG_CODE_MAP.get(src_lang, f"{src_lang}_XX")
        tgt_code = self.LANG_CODE_MAP.get(tgt_lang, f"{tgt_lang}_XX")
        self.tokenizer.src_lang = src_code
        inputs = self.tokenizer(texts, return_tensors="pt", padding=True, truncation=True, max_length=max_length)
        inputs = {k: v.to(self.device) for k, v in inputs.items()}
        forced_bos_token_id = self.tokenizer.lang_code_to_id[tgt_code]
        with torch.no_grad():
            outputs = self.model.generate(**inputs, forced_bos_token_id=forced_bos_token_id, max_length=max_length)
        return self.tokenizer.batch_decode(outputs, skip_special_tokens=True)
