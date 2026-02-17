"""Improved Training Script with Advanced Techniques"""
import sys
sys.path.append("../src")

from data.dataset_loader import FreeDatasetLoader
from data.preprocessor import DataPreprocessor
from training.trainer import NMTTrainer
from training.advanced_techniques import CurriculumLearning, QualityFiltering
from models.marian_model import MarianTranslator
from agent.language_detector import LanguageDetector

print("Loading data...")
loader = FreeDatasetLoader()
data = loader.create_few_shot_dataset(("en", "es"), n_shots=1000)

print("Preprocessing...")
preprocessor = DataPreprocessor()
clean_data = preprocessor.process_dataset(data)

print("Applying curriculum learning...")
curriculum = CurriculumLearning(difficulty_metric="length")
sorted_data = curriculum.sort_by_curriculum(clean_data)

print("Quality filtering...")
detector = LanguageDetector()
filtered_data = QualityFiltering.filter_by_length_ratio(sorted_data)
filtered_data = QualityFiltering.filter_by_repetition(filtered_data)

print(f"Final dataset size: {len(filtered_data)}")

print("Training...")
model = MarianTranslator("Helsinki-NLP/opus-mt-en-es")
trainer = NMTTrainer(model.model, model.tokenizer)
trainer.train(filtered_data, num_epochs=3, batch_size=8)

print("Training complete! Cost: $0.00")
