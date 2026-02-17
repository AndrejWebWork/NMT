"""Comprehensive Evaluation Script"""
import sys
sys.path.append("../src")

from evaluation.metrics import NMTEvaluator
from evaluation.comprehensive_eval import ComprehensiveEvaluator
from evaluation.bias_detection import BiasEvaluator
from evaluation.benchmarking import PerformanceBenchmark, QualityBenchmark
from models.marian_model import MarianTranslator

print("Loading model...")
model = MarianTranslator("Helsinki-NLP/opus-mt-en-es")

print("\n=== Standard Metrics ===")
evaluator = NMTEvaluator()
test_data = [
    {"source": "Hello world", "target": "Hola mundo"},
    {"source": "Good morning", "target": "Buenos días"}
]
results = evaluator.evaluate_model(model, test_data)
print(f"BLEU: {results['bleu']:.2f}")
print(f"chrF++: {results['chrf']:.2f}")
print(f"TER: {results['ter']:.2f}")

print("\n=== Comprehensive Evaluation ===")
comp_eval = ComprehensiveEvaluator()
sources = [item["source"] for item in test_data]
targets = [model.translate_single(s) for s in sources]
comp_results = comp_eval.evaluate_batch(sources, targets)
print(f"Hallucination rate: {comp_results['aggregate']['hallucination_rate']:.2%}")
print(f"Entity preservation: {comp_results['aggregate']['avg_entity_preservation']:.2%}")
print(f"Quality score: {comp_results['aggregate']['avg_quality_score']:.2f}")

print("\n=== Bias Evaluation ===")
bias_eval = BiasEvaluator()
bias_results = bias_eval.evaluate_bias(sources, targets)
print(f"Bias rate: {bias_results['bias_rate']:.2%}")

print("\n=== Performance Benchmark ===")
perf = PerformanceBenchmark.benchmark_latency(model, "Hello world", num_runs=5)
print(f"Avg latency: {perf['avg_latency_ms']:.2f}ms")

print("\n=== Quality Comparison ===")
comparison = QualityBenchmark.compare_to_baseline("marian_en-es", results['bleu'], results['chrf'])
print(f"Verdict: {comparison['verdict']}")

print("\nEvaluation complete! Cost: $0.00")
