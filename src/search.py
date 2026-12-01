import json
import numpy as np
from sentence_transformers import SentenceTransformer, util

with open("data/chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)

vectors = np.load("data/vectors.npy")
model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

question = input("اكتب سؤالك: ")
q_vec = model.encode(question)

scores = util.cos_sim(q_vec, vectors)[0]
top = scores.argsort(descending=True)[:3]

for i in top:
    i = int(i)
    c = chunks[i]
    print("---")
    print("مادة", c["article"], "| تشابه", round(float(scores[i]), 3))
    print(c["text"][:300])