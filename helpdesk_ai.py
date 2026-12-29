from pathlib import Path
from google import genai

folder = Path(__file__).parent / "guides"
guides = ""
for guide in folder.glob("*.txt"):
    text = guide.read_text(encoding="utf-8-sig", errors="replace")
    guides += f"\n--- {guide.stem} ---\n{text}\n"

question = input("What is the problem? ")

prompt = f"""You are a hospital IT help desk assistant.
Answer using only the guides below, in short simple steps.
Name the guide you used.
If no guide covers the problem, say: I don't have a guide for that. Please call ICT.

Guides:
{guides}

Question: {question}"""

client = genai.Client()
reply = client.interactions.create(model="gemini-3.8-flash", input=prompt)
print(reply.output_text)