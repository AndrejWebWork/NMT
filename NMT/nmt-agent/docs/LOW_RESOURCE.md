# Low-Resource Techniques

## 1. Few-Shot Learning
Fine-tune on ≤1,000 parallel pairs
**Implementation**: `src/training/trainer.py`

## 2. Transfer Learning
Pretrain on high-resource, adapt to low-resource
**Models**: mBART-50, mT5

## 3. Back-Translation
Generate synthetic parallel data from monolingual
**Implementation**: `src/data/preprocessor.py`

## 4. Data Augmentation
- Word dropout (10%)
- Character noise (5%)
**Implementation**: `DataAugmenter` class

## 5. Subword Tokenization
SentencePiece/BPE for handling rare words
**Built-in**: All models use subword tokenization

## 6. Zero-Shot Translation
Leverage multilingual models for unseen pairs
**Models**: mBART-50 (50 languages)
