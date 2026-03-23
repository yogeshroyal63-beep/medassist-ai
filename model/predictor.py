import torch
import torch.nn.functional as F
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import joblib

MODEL_PATH = "saved_model/final_model"

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Predictor using device: {device}")

tokenizer     = AutoTokenizer.from_pretrained(MODEL_PATH)
model         = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)
label_encoder = joblib.load("saved_model/label_encoder.pkl")

model.to(device)
model.eval()


def predict(symptoms):
    """
    Run BERT inference on symptom text.
    Returns top 3 predictions with confidence scores.
    """
    inputs = tokenizer(
        symptoms,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=128
    )

    inputs = {k: v.to(device) for k, v in inputs.items()}

    with torch.no_grad():
        outputs = model(**inputs)

    logits = outputs.logits
    probs  = F.softmax(logits, dim=1)

    top_probs, top_indices = torch.topk(probs, 3)

    predictions = []
    for prob, idx in zip(top_probs[0], top_indices[0]):
        condition = label_encoder.inverse_transform([idx.item()])[0]
        predictions.append({
            "condition":  condition,
            "confidence": round(prob.item(), 4)
        })

    return predictions
