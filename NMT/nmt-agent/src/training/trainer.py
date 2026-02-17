import torch
from torch.utils.data import DataLoader, Dataset
from transformers import AdamW, get_linear_schedule_with_warmup
from tqdm import tqdm
import os
from typing import Dict, List


class TranslationDataset(Dataset):
    def __init__(self, data: List[Dict], tokenizer, max_length=512):
        self.data = data
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        item = self.data[idx]
        src = self.tokenizer(item["source"], max_length=self.max_length, truncation=True, padding="max_length", return_tensors="pt")
        tgt = self.tokenizer(item["target"], max_length=self.max_length, truncation=True, padding="max_length", return_tensors="pt")
        return {
            "input_ids": src["input_ids"].squeeze(),
            "attention_mask": src["attention_mask"].squeeze(),
            "labels": tgt["input_ids"].squeeze()
        }


class NMTTrainer:
    def __init__(self, model, tokenizer, device="cpu", learning_rate=5e-5, gradient_accumulation_steps=4, max_grad_norm=1.0):
        self.model = model.to(device)
        self.tokenizer = tokenizer
        self.device = device
        self.gradient_accumulation_steps = gradient_accumulation_steps
        self.max_grad_norm = max_grad_norm
        self.optimizer = AdamW(model.parameters(), lr=learning_rate)
    
    def train(self, train_data: List[Dict], num_epochs=3, batch_size=8, checkpoint_dir="./checkpoints", eval_data=None):
        os.makedirs(checkpoint_dir, exist_ok=True)
        dataset = TranslationDataset(train_data, self.tokenizer)
        dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
        total_steps = len(dataloader) * num_epochs // self.gradient_accumulation_steps
        scheduler = get_linear_schedule_with_warmup(self.optimizer, num_warmup_steps=100, num_training_steps=total_steps)
        self.model.train()
        global_step = 0
        for epoch in range(num_epochs):
            epoch_loss = 0
            progress_bar = tqdm(dataloader, desc=f"Epoch {epoch+1}/{num_epochs}")
            for step, batch in enumerate(progress_bar):
                batch = {k: v.to(self.device) for k, v in batch.items()}
                outputs = self.model(**batch)
                loss = outputs.loss / self.gradient_accumulation_steps
                loss.backward()
                if (step + 1) % self.gradient_accumulation_steps == 0:
                    torch.nn.utils.clip_grad_norm_(self.model.parameters(), self.max_grad_norm)
                    self.optimizer.step()
                    scheduler.step()
                    self.optimizer.zero_grad()
                    global_step += 1
                epoch_loss += loss.item()
                progress_bar.set_postfix({"loss": loss.item()})
            avg_loss = epoch_loss / len(dataloader)
            print(f"Epoch {epoch+1} - Avg Loss: {avg_loss:.4f}")
            checkpoint_path = os.path.join(checkpoint_dir, f"checkpoint-epoch-{epoch+1}")
            self.save_checkpoint(checkpoint_path)
    
    def save_checkpoint(self, path: str):
        os.makedirs(path, exist_ok=True)
        self.model.save_pretrained(path)
        self.tokenizer.save_pretrained(path)
        print(f"Checkpoint saved to {path}")
