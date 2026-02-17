"""Training script for low-resource NMT"""
import sys
sys.path.append("../src")
from data.dataset_loader import FreeDatasetLoader
from data.preprocessor import DataPreprocessor
from training.trainer import NMTTrainer
from models.marian_model import MarianTranslator

loader = FreeDatasetLoader()
data = loader.create_few_shot_dataset(("en", "es"), n_shots=1000)
preprocessor = DataPreprocessor()
clean_data = preprocessor.process_dataset(data)

model = MarianTranslator("Helsinki-NLP/opus-mt-en-es")
trainer = NMTTrainer(model.model, model.tokenizer)
trainer.train(clean_data, num_epochs=3)
