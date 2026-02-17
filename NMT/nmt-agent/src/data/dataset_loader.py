from typing import List, Tuple, Optional, Dict
from datasets import load_dataset
from pathlib import Path


class FreeDatasetLoader:
    def __init__(self, cache_dir="./data/cache"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
    
    def load_opus(self, dataset_name: str, lang_pair: Tuple[str, str], split="train", max_samples=None) -> List[Dict]:
        src_lang, tgt_lang = lang_pair
        try:
            dataset = load_dataset("opus100", f"{src_lang}-{tgt_lang}", split=split, cache_dir=str(self.cache_dir))
            parallel_data = []
            for i, item in enumerate(dataset):
                if max_samples and i >= max_samples:
                    break
                parallel_data.append({
                    "source": item["translation"][src_lang],
                    "target": item["translation"][tgt_lang],
                    "source_lang": src_lang,
                    "target_lang": tgt_lang
                })
            return parallel_data
        except Exception as e:
            print(f"Error loading OPUS: {e}")
            return []
    
    def load_flores200(self, lang_pair: Tuple[str, str], split="dev") -> List[Dict]:
        src_lang, tgt_lang = lang_pair
        try:
            dataset = load_dataset("facebook/flores", f"{src_lang}-{tgt_lang}", split=split, cache_dir=str(self.cache_dir))
            return [{
                "source": item["sentence_" + src_lang],
                "target": item["sentence_" + tgt_lang],
                "source_lang": src_lang,
                "target_lang": tgt_lang
            } for item in dataset]
        except Exception as e:
            print(f"Error loading FLORES-200: {e}")
            return []
    
    def load_monolingual(self, lang: str, max_samples=100000) -> List[str]:
        try:
            dataset = load_dataset("cc100", lang=lang, split="train", streaming=True, cache_dir=str(self.cache_dir))
            sentences = []
            for i, item in enumerate(dataset):
                if i >= max_samples:
                    break
                sentences.append(item["text"])
            return sentences
        except Exception as e:
            print(f"Error loading monolingual: {e}")
            return []
    
    def create_few_shot_dataset(self, lang_pair: Tuple[str, str], n_shots=1000) -> List[Dict]:
        print(f"Creating {n_shots}-shot dataset for {lang_pair}")
        data = self.load_opus("tatoeba", lang_pair, max_samples=n_shots)
        if len(data) < n_shots:
            flores_data = self.load_flores200(lang_pair)
            data.extend(flores_data[:n_shots - len(data)])
        return data[:n_shots]
    
    def save_parallel_corpus(self, data: List[Dict], output_dir: str, prefix="corpus"):
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        with open(output_path / f"{prefix}.src", "w", encoding="utf-8") as f_src, \
             open(output_path / f"{prefix}.tgt", "w", encoding="utf-8") as f_tgt:
            for item in data:
                f_src.write(item["source"].strip() + "\n")
                f_tgt.write(item["target"].strip() + "\n")
        print(f"Saved {len(data)} pairs to {output_dir}")
