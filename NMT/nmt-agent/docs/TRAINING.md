# Training Guide

## Quick Start

```bash
python scripts/train_low_resource.py
```

## Few-Shot Training

```python
from data.dataset_loader import FreeDatasetLoader
from training.trainer import NMTTrainer

loader = FreeDatasetLoader()
data = loader.create_few_shot_dataset(("en", "yo"), n_shots=500)

trainer = NMTTrainer(model, tokenizer)
trainer.train(data, num_epochs=5)
```

## Transfer Learning

1. Start with pretrained mBART-50
2. Fine-tune on target language pair
3. Use gradient accumulation for memory efficiency

## Back-Translation

```python
from data.preprocessor import BackTranslator

bt = BackTranslator(forward_model, backward_model)
synthetic = bt.generate_synthetic_pairs(monolingual_data)
```

## CPU Optimization
- Gradient accumulation (4 steps)
- Batch size 8
- Mixed precision (optional)
