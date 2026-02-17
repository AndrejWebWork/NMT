import sacrebleu
from typing import List, Dict


class NMTEvaluator:
    def __init__(self):
        pass
    
    def compute_bleu(self, predictions: List[str], references: List[List[str]], lowercase=False) -> Dict[str, float]:
        bleu = sacrebleu.corpus_bleu(predictions, references, lowercase=lowercase)
        return {
            "bleu": bleu.score,
            "bleu_precisions": bleu.precisions,
            "bleu_bp": bleu.bp,
            "bleu_ratio": bleu.sys_len / bleu.ref_len
        }
    
    def compute_chrf(self, predictions: List[str], references: List[List[str]]) -> Dict[str, float]:
        chrf = sacrebleu.corpus_chrf(predictions, references)
        return {"chrf": chrf.score}
    
    def compute_ter(self, predictions: List[str], references: List[List[str]]) -> Dict[str, float]:
        ter = sacrebleu.corpus_ter(predictions, references)
        return {"ter": ter.score}
    
    def evaluate_all(self, predictions: List[str], references: List[List[str]]) -> Dict[str, float]:
        results = {}
        results.update(self.compute_bleu(predictions, references))
        results.update(self.compute_chrf(predictions, references))
        results.update(self.compute_ter(predictions, references))
        return results
    
    def evaluate_model(self, model, test_data: List[Dict[str, str]], batch_size=16) -> Dict[str, float]:
        predictions = []
        references = []
        for i in range(0, len(test_data), batch_size):
            batch = test_data[i:i+batch_size]
            sources = [item["source"] for item in batch]
            targets = [item["target"] for item in batch]
            preds = model.translate(sources)
            predictions.extend(preds)
            references.extend([[t] for t in targets])
        return self.evaluate_all(predictions, references)
