def chunk_text(text, max_chars=800, overlap=100):
    if len(text) <= max_chars:
        return [text]
    chunks = []
    start = 0
    while start < len(text):
        end = start + max_chars
        chunks.append(text[start:end])
        if end >= len(text):
            break
        start = end - overlap
    return chunks


if __name__ == "__main__":
    import json

    with open("data/articles_norm.json", encoding="utf-8") as f:
        data = json.load(f)
    
    with open("data/articles.json", encoding="utf-8") as f2:
        heads = {a["n"]: a["heading"] for a in json.load(f2)["articles"]}
    all_chunks = []
    for item in data["articles"]:
        parts = chunk_text(item["text"])
        for i, part in enumerate(parts):
            all_chunks.append(
                {"article": item["n"], "heading": heads[item["n"]], "part": i, "text": part}
            )

    with open("data/chunks.json", "w", encoding="utf-8") as f:
        json.dump(all_chunks, f, ensure_ascii=False, indent=2)

    print(len(data["articles"]), "articles ->", len(all_chunks), "chunks")