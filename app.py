import csv
import re
import time
from datetime import datetime
from pathlib import Path
import streamlit as st
from google import genai

MODEL = "gemini-3.8-flash"
here = Path(__file__).parent
log_file = here / "log.csv"
files = list((here / "guides").glob("*.txt"))
texts = {g.stem: g.read_text(encoding="utf-8-sig", errors="replace") for g in files}
guides = "".join(f"\n--- {name} ---\n{text}\n" for name, text in texts.items())
ignore = {"a", "an", "the", "is", "are", "my", "i", "it", "to", "on", "or", "and", "of", "not", "no", "has", "working"}

@st.cache_resource
def get_client():
    return genai.Client()

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - ignore

def closest_guide(question):
    scores = {name: len(words(question) & words(name + " " + text)) for name, text in texts.items()}
    best = max(scores, key=scores.get, default=None)
    return best if best and scores[best] > 0 else None

def save_row(row):
    new = not log_file.exists()
    with log_file.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new:
            writer.writerow(["id", "guide", "seconds", "source", "solved", "worked"])
        writer.writerow(row)

st.title("ICT Help Desk Assistant")
st.caption("Do not enter patient details.")
question = st.text_input("What is the problem?")

if st.button("Ask") and question:
    prompt = f"""You are a hospital IT help desk assistant.
Answer using only the guides below, in short numbered steps.
Start with "Guide used: " and the exact guide name.
If no guide covers the problem, say: I don't have a guide for that. Please call ICT.

Guides:
{guides}

Question: {question}"""
    start = time.time()
    try:
        with st.spinner("Please wait..."):
            reply = get_client().interactions.create(model="gemini-3.1-flash-lite", input=prompt)
        answer = reply.output_text
        first_line = answer.strip().split("\n")[0].lower().replace("-", " ")
        used = next((n for n in texts if n.replace("-", " ") in first_line), "none")
        source = "AI"
    except Exception as error:
        print(error)
        name = closest_guide(question)
        used = name or "none"
        answer = texts[name] if name else "No matching guide. Please call ICT."
        source = "offline"
    st.session_state.result = {
        "id": datetime.now().isoformat(timespec="seconds"),
        "guide": used,
        "seconds": round(time.time() - start, 1),
        "source": source,
        "answer": answer,
        "rated": False,
    }
    r = st.session_state.result
    save_row([r["id"], r["guide"], r["seconds"], r["source"], ""])

if "result" in st.session_state:
    r = st.session_state.result
    if r["source"] == "offline":
        st.warning("The AI is unavailable. Showing the closest guide. If it doesn't fit, call ICT.")
    st.markdown(r["answer"])
    st.caption(f"Answered in {r['seconds']} seconds")
    if not r["rated"]:
        line = next((l for l in texts.get(r["guide"], "").splitlines() if l.startswith("Steps:")), "")
        steps = [s for s in re.split(r"(?<=\.)\s+", line.removeprefix("Steps:").strip()) if s]
        ticked, none_worked, choice = [], False, None
        if steps:
            st.write("Tick what worked:")
            ticked = [s for i, s in enumerate(steps) if st.checkbox(s, key=f"{r['id']}-{i}")]
            none_worked = st.checkbox("None of these worked", key=f"{r['id']}-none")

        if none_worked:
            st.error("Please call ICT for help.")
            if st.button("Send feedback"):
                choice = "no"
        else:
            st.write("Did this solve your problem?")
            yes, no = st.columns(2)
            if yes.button("Yes"):
                choice = "yes"
            if no.button("No"):
                choice = "no"

        if choice:
            worked = "none" if none_worked else "; ".join(ticked) if choice == "yes" else ""
            save_row([r["id"], r["guide"], r["seconds"], r["source"], choice, worked])
            r["rated"] = True
            st.rerun()
    else:
        st.success("Thank you. If the problem continues, call ICT.")