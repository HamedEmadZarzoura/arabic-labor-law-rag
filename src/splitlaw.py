import json

SOURCE_URL = "ضع هنا الرابط من fetch_law.py"


def load_lines(path="data/raw/labor.txt"):
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def body_lines(lines):
    # نقطع عند بداية نموذج الإبلاغ عن خطأ
    for i, line in enumerate(lines):
        if "البريد الإلكتروني" in line and len(line.strip()) < 30:
            return lines[:i]
    return lines


def split_articles(lines):
    first = {}
    order = []
    for i, line in enumerate(lines):
        h = line.strip()
        if h.startswith("المادة") and (h.endswith(":") or (len(h) < 45 and " من " not in h and "،" not in h)) and h not in first:
            first[h] = i
            order.append(h)
    articles = []
    for n, h in enumerate(order):
        start = first[h]
        end = first[order[n + 1]] if n + 1 < len(order) else len(lines)
        text = "\n".join(x.strip() for x in lines[start + 1 : end] if x.strip())
        articles.append({"n": n + 1, "heading": h.rstrip(":").strip(), "text": text})
    return articles


if __name__  == "__main__":
    articles = split_articles(body_lines(load_lines()))
    with open("data/articles.json", "w", encoding="utf-8") as f:
        json.dump(
            {"source": SOURCE_URL, "articles": articles},
            f,
            ensure_ascii=False,
            indent=2,
        )
    print(len(articles))