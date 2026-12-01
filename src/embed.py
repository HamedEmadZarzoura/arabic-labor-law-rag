import json
import numpy as np
from sentence_transformers import SentenceTransformer

with open("data/chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)

texts = [c["text"] for c in chunks]

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
vectors = model.encode(texts, batch_size=32, show_progress_bar=True)

np.save("data/vectors.npy", vectors)
print(vectors.shape)