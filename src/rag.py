import json

import numpy as np
from google import genai
from sentence_transformers import SentenceTransformer, util

with open("data/chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)
vectors = np.load("data/vectors.npy")
model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
client = genai.Client()

STOP = ["كم", "مدة", "ما", "هي", "هل", "كيف", "ماذا", "في", "من", "علي", "عن"]


def norm(t):
    for a, b in [("ة", "ه"), ("ى", "ي"), ("أ", "ا"), ("إ", "ا"), ("آ", "ا")]:
        t = t.replace(a, b)
    return t


def answer(question):
    q = model.encode(question)
    scores = util.cos_sim(q, vectors)[0]

    words = []
    for w in norm(question).replace("؟", " ").split():
        if w.startswith("ال") and len(w) > 4:
            w = w[2:]
        if w not in STOP and len(w) > 2:
            words.append(w)

    combined = []
    for i in range(len(chunks)):
        text = norm(chunks[i]["text"])
        hits = sum(1 for w in words if w in text)
        combined.append(float(scores[i]) + 0.5 * hits / max(len(words), 1))

    top = sorted(range(len(chunks)), key=lambda i: combined[i], reverse=True)[:5]
    near = set(top)
    for i in top:
        if i > 0:
            near.add(i - 1)
        if i < len(chunks) - 1:
            near.add(i + 1)
    top = sorted(near)

    parts = []
    headings = []
    for i in top:
        c = chunks[int(i)]
        parts.append("[" + c["heading"] + "]\n" + c["text"])
        if c["heading"] not in headings:
            headings.append(c["heading"])
    context = "\n\n".join(parts)

    prompt = (
        "أنت مساعد قانوني. جاوب على السؤال بالعربية "
        "من النصوص التالية فقط، واذكر رقم المادة. "
        "لو الإجابة مش موجودة في النصوص قل ذلك.\n\n"
        "النصوص:\n" + context + "\n\nالسؤال: " + question
    )
    resp = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
    return resp.text, headings