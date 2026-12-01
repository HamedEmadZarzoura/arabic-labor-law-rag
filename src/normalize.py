import unicodedata

def remove_diacritics(text):
    text = "".join(c for c in text if not unicodedata.combining(c))
    return text.replace("ـ", "")

def normalize_letters(text):
    for old in "أإآ":
        text = text.replace(old, "ا")
    return text.replace("ى", "ي")

def normalize(text):
    text = remove_diacritics(text)
    text = normalize_letters(text)
    return " ".join(text.split())

if __name__ == "__main__":
    import json

    with open("data/articles.json", encoding="utf-8") as f:
        data = json.load(f)

    tat = "ا" + chr(1600) + "ل"
    print("tatweel:", len(tat), len(remove_diacritics(tat)))

    for item in data["articles"]:
        item["text"] = normalize(item["text"])
        item["heading"] = normalize(item["heading"])

    with open("data/articles_norm.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("done", len(data["articles"]))