import json

with open("data/articles.json", encoding="utf-8") as f:
    arts = json.load(f)["articles"]

lens = sorted(((len(a["text"]), a["n"]) for a in arts))
print("count:", len(arts))
print("shortest 3:", lens[:3])
print("longest 3:", lens[-3:])
print("average:", sum(x for x, _ in lens) // len(lens))
with open("data/short.txt", "w", encoding="utf-8") as f:
    f.write("\n---\n".join(a["text"] for a in arts if a["n"] in (31, 126, 140)))