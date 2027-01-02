import csv
import re
import time
from datetime import datetime
from pathlib import Path
import streamlit as st
from google import genai

MODEL = "gemini-3.1-flash-lite"
DEPARTMENTS = ["Outpatient", "Inpatient", "Maternity", "Laboratory", "Pharmacy",
               "Radiology", "Records", "Accounts", "Administration", "Other"]

here = Path(__file__).parent
texts = {g.stem: g.read_text(encoding="utf-8-sig", errors="replace")
         for g in (here / "guides").glob("*.txt")}
guides = "".join(f"\n--- {n} ---\n{t}\n" for n, t in texts.items())
ignore = {"a", "an", "the", "is", "are", "my", "i", "it", "to", "on", "or", "and", "of", "not", "no", "has", "working"}

@st.cache_resource
def get_client():
    return genai.Client(http_options={"timeout": 15000})

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - ignore

def closest_guide(question):
    scores = {n: len(words(question) & words(n + " " + t)) for n, t in texts.items()}
    best = max(scores, key=scores.get, default=None)
    return best if best and scores[best] > 0 else None

def append_row(filename, row):
    path = here / filename
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=row.keys())
        if new:
            writer.writeheader()
        writer.writerow(row)

def log(r, solved="", worked=""):
    keys = ["id", "name", "department", "guide", "seconds", "source"]
    append_row("log.csv", {**{k: r[k] for k in keys}, "solved": solved, "worked": worked})

@st.fragment(run_every="1s")
def clock():
    st.markdown(
        f"<div style='text-align:right;color:#1565C0;font-weight:600'>"
        f"🕒 {datetime.now():%d %b %Y, %H:%M:%S}</div>",
        unsafe_allow_html=True,
    )

clock()
st.markdown("""
<div style="background:linear-gradient(135deg,#0D47A1,#42A5F5);padding:24px;border-radius:16px;margin-bottom:20px">
  <div style="color:white;font-size:32px;font-weight:700">💻 ICT Help Desk Assistant</div>
  <div style="color:#E3F2FD">Quick help for IT problems. Do not enter patient details.</div>
</div>
""", unsafe_allow_html=True)

name = st.text_input("Your name")
department = st.selectbox("Your department", DEPARTMENTS, index=None, placeholder="Choose one")
question = st.text_input("What is the problem?")
st.caption("Your name and unsolved problems are shared with the ICT team.")
ask = st.button("Ask", type="primary", use_container_width=True)

if ask and not (name.strip() and department and question.strip()):
    st.session_state.pop("result", None)
    st.warning("Enter your name, department and problem.")
elif ask:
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
            reply = get_client().interactions.create(model=MODEL, input=prompt)
        answer = reply.output_text
        first_line = answer.strip().split("\n")[0].lower().replace("-", " ")
        used = next((n for n in texts if n.replace("-", " ") in first_line), "none")
        source = "AI"
    except Exception as error:
        print(error)
        used = closest_guide(question) or "none"
        answer = texts.get(used, "No matching guide. Please call ICT.")
        source = "offline"
    st.session_state.result = {
        "id": datetime.now().isoformat(timespec="seconds"), "name": name.strip(),
        "department": department, "problem": question.strip(), "guide": used,
        "seconds": round(time.time() - start, 1), "source": source,
        "answer": answer, "rated": False,
    }
    log(st.session_state.result)

if "result" in st.session_state:
    r = st.session_state.result
    if r["source"] == "offline":
        st.warning("The AI couldn't respond. Showing the closest guide. If it doesn't fit, call ICT.")
    st.markdown(r["answer"].replace("\n", "  \n"))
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
            if st.button("Send to ICT"):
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
            log(r, choice, worked)
            if choice == "no":
                append_row("tickets.csv", {
                    "id": r["id"], "name": r["name"], "department": r["department"],
                    "problem": r["problem"], "guide": r["guide"],
                    "status": "open", "closed": "", "fixed_by": ""})
            r["rated"] = True
            st.rerun()
    else:
        st.success("Thank you. If the problem continues, call ICT.")