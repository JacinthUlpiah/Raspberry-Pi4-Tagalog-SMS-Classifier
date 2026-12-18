import torch
from transformers import AutoModelForSequenceClassification
from src.model.config import MODEL_NAME, NUM_LABELS

def load_model():
    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME,
        num_labels=NUM_LABELS
    )
    return model

