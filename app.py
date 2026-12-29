from pathlib import Path
import streamlit as st
from google import genai

st.title("ICT Help Desk Assistant")
st.caption("Do not enter patient details.")

folder = Path(__file__).parent / "guides"
guides = ""
for guide in folder.glob("*.txt"):
    text = guide.read_text(encoding="utf-8-sig", errors="replace")
    guides += f"\n--- {guide.stem} ---\n{text}\n"

question = st.text_input("What is the problem?")

if st.button("Ask") and question:
    prompt = f"""You are a hospital IT help desk assistant.
Answer using only the guides below, in short numbered steps.
Name the guide you used.
If no guide covers the problem, say: I don't have a guide for that. Please call ICT.

Guides:
{guides}

Question: {question}"""
    try:
        with st.spinner("Please wait..."):
            client = genai.Client()
            reply = client.interactions.create(model="gemini-3.1-flash-lite", input=prompt)
        st.write(reply.output_text)
    except Exception as error:
        print(error)
        st.warning("The AI is unavailable. Showing the closest guide. If it doesn't fit, call ICT.")

        import re
        ignore = {"a", "an", "the", "is", "are", "my", "i", "it", "to", "on", "or", "and", "of", "not", "no", "has", "working"}

        def words(text):
            return set(re.findall(r"[a-z0-9]+", text.lower())) - ignore

        best_text, best_score = None, 0
        for guide in folder.glob("*.txt"):
            text = guide.read_text(encoding="utf-8-sig", errors="replace")
            score = len(words(question) & words(guide.stem + " " + text))
            if score > best_score:
                best_text, best_score = text, score

        if best_text:
            st.text(best_text)
        else:
            st.write("No matching guide. Please call ICT.")