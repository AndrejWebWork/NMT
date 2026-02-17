"""Benchmarking Suite for NMT Quality Comparison"""
import time
from typing import List, Dict
import numpy as np


class PerformanceBenchmark:
    """Benchmark translation performance"""
    
    @staticmethod
    def benchmark_throughput(model, texts: List[str], num_runs: int = 3) -> Dict:
        """Benchmark translation throughput"""
        times = []
        
        for _ in range(num_runs):
            start = time.time()
            model.translate(texts)
            end = time.time()
            times.append(end - start)
        
        avg_time = np.mean(times)
        throughput = len(texts) / avg_time
        
        return {
            "avg_time_seconds": avg_time,
            "throughput_sentences_per_sec": throughput,
            "num_sentences": len(texts),
            "num_runs": num_runs
        }
    
    @staticmethod
    def benchmark_latency(model, text: str, num_runs: int = 10) -> Dict:
        """Benchmark single-sentence latency"""
        times = []
        
        for _ in range(num_runs):
            start = time.time()
            model.translate_single(text)
            end = time.time()
            times.append((end - start) * 1000)
        
        return {
            "avg_latency_ms": np.mean(times),
            "min_latency_ms": np.min(times),
            "max_latency_ms": np.max(times),
            "std_latency_ms": np.std(times)
        }


class QualityBenchmark:
    """Benchmark translation quality against baselines"""
    
    BASELINE_SCORES = {
        "marian_en-es": {"bleu": 42.5, "chrf": 65.3},
        "mbart_en-es": {"bleu": 38.2, "chrf": 62.1},
        "flores200_en-es": {"bleu": 45.0, "chrf": 68.0}
    }
    
    @staticmethod
    def compare_to_baseline(model_name: str, bleu: float, chrf: float) -> Dict:
        """Compare scores to known baselines"""
        baseline = QualityBenchmark.BASELINE_SCORES.get(model_name, {})
        
        if not baseline:
            return {"comparison": "No baseline available"}
        
        bleu_diff = bleu - baseline.get("bleu", 0)
        chrf_diff = chrf - baseline.get("chrf", 0)
        
        return {
            "model": model_name,
            "bleu": {"score": bleu, "baseline": baseline.get("bleu"), "diff": bleu_diff},
            "chrf": {"score": chrf, "baseline": baseline.get("chrf"), "diff": chrf_diff},
            "verdict": "Better" if bleu_diff > 0 else "Worse" if bleu_diff < 0 else "Equal"
        }
