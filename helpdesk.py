import re
from pathlib import Path

folder = Path(__file__).parent / "guides"
ignore = {"a", "an", "the", "is", "are", "my", "i", "it", "to", "on", "or", "and", "of", "not", "no", "has"}

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - ignore

question = input("What is the problem? ")

best_guide = None
best_score = 0

for guide in folder.glob("*.txt"):
    text = guide.read_text(encoding="utf-8-sig", errors="replace")
    score = len(words(question) & words(guide.stem + " " + text))
    if score > best_score:
        best_guide = text
        best_score = score

if best_guide:
    print(best_guide)
else:
    print("I don't have a guide for that. Please call ICT.")