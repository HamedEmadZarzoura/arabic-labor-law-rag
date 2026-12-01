
import re

with open("data/raw/labor.txt", encoding="utf-8") as f:
    lines = f.read().split("\n")

# نص القانون بس: نقطع عند بداية نموذج "أبلغ عن خطأ"
end = len(lines)
for i, line in enumerate(lines):
    if "البريد الإلكتروني" in line and len(line.strip()) < 30:
        end = i
        break
print("body ends at line:", end)

body = lines[:end]
heads = [(i, l.strip()) for i, l in enumerate(body) if l.strip().startswith("المادة") and l.strip().endswith(":")]
print("headings with colon in body:", len(heads))
print("unique:", len(set(h for _, h in heads)))