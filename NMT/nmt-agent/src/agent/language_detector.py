import fasttext
import os
from typing import Tuple, Optional
import urllib.request


class LanguageDetector:
    MODEL_URL = "https://dl.fbaipublicfiles.com/fasttext/supervised-models/lid.176.bin"
    
    def __init__(self, model_path: Optional[str] = None):
        if model_path is None:
            model_path = self._download_model()
        self.model = fasttext.load_model(model_path)
    
    def _download_model(self) -> str:
        model_dir = os.path.expanduser("~/.cache/nmt-agent")
        os.makedirs(model_dir, exist_ok=True)
        model_path = os.path.join(model_dir, "lid.176.bin")
        if not os.path.exists(model_path):
            print("Downloading fastText language detection model...")
            urllib.request.urlretrieve(self.MODEL_URL, model_path)
            print(f"Model downloaded to {model_path}")
        return model_path
    
    def detect(self, text: str, k=1) -> Tuple[str, float]:
        predictions = self.model.predict(text.replace("\n", " "), k=k)
        lang_code = predictions[0][0].replace("__label__", "")
        confidence = float(predictions[1][0])
        return lang_code, confidence
    
    def is_supported(self, text: str, supported_langs: list, threshold=0.5) -> bool:
        lang, conf = self.detect(text)
        return lang in supported_langs and conf >= threshold
