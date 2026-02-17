# Model Selection & Justification

## MarianNMT
**Why**: Fast, CPU-optimized, 300+ language pairs
**Use Case**: Production inference, high-resource pairs
**Cost**: $0 (open-source)

## mBART-50
**Why**: Multilingual pretraining, shared representations
**Use Case**: Low-resource transfer learning, zero-shot
**Cost**: $0 (open-source)

## mT5-Small
**Why**: Task-agnostic, fine-tuning friendly
**Use Case**: Few-shot adaptation, endangered languages
**Cost**: $0 (open-source)

## Selection Strategy
1. Marian for known pairs (fast)
2. mBART for low-resource (multilingual)
3. mT5 for few-shot (adaptable)
