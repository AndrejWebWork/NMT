# System Architecture

## Overview
Low-Resource NMT Agent with intelligent routing, auto-detection, and quality scoring.

## Components

### 1. Data Pipeline
- **Dataset Loader**: OPUS, FLORES-200, CC100
- **Preprocessor**: Cleaning, normalization, deduplication
- **Augmenter**: Word dropout, noise injection
- **Back-translator**: Synthetic parallel data generation

### 2. Models
- **MarianNMT**: Fast, CPU-optimized, 300+ pairs
- **mBART-50**: Multilingual, 50 languages
- **mT5-Small**: Transfer learning capable

### 3. Training
- CPU-optimized with gradient accumulation
- Checkpointing and reproducibility
- Few-shot fine-tuning support

### 4. Agent
- Auto language detection (fastText)
- Model routing and selection
- Translation caching
- Quality scoring

### 5. Deployment
- FastAPI REST API
- Docker containerization
- AWS EC2 Free Tier compatible

## Cost: $0.00
