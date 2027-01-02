import csv
from datetime import datetime
from pathlib import Path
import streamlit as st

ICT_TEAM = ["Member 1", "Member 2", "Member 3", "Member 4"]
path = Path(__file__).parent / "tickets.csv"

def show_time(value):
    return datetime.fromisoformat(value).strftime("%d %b %Y, %H:%M")

@st.fragment(run_every="1s")
def clock():
    st.markdown(
        f"<div style='text-align:right;color:#1565C0;font-weight:600'>"
        f"🕒 {datetime.now():%d %b %Y, %H:%M:%S}</div>",
        unsafe_allow_html=True,
    )

@st.fragment(run_every="5s")
def board():
    rows = []
    if path.exists():
        with path.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    for r in rows:
        r["solution"] = r.get("solution") or ""

    open_count = sum(r["status"] == "open" for r in rows)
    left, right = st.columns(2)
    left.metric("Open", open_count)
    right.metric("Solved", len(rows) - open_count)

    if len(rows) > st.session_state.get("seen", len(rows)):
        st.toast("New ticket received", icon="🔔")
    st.session_state.seen = len(rows)

    st.subheader("Waiting for ICT")
    for r in rows:
        if r["status"] != "open":
            continue
        with st.container(border=True):
            st.text(f"Problem: {r['problem']}\n"
                    f"Raised by: {r['name']} ({r['department']})\n"
                    f"Raised on: {show_time(r['id'])}\n"
                    f"Guide tried: {r['guide']}")
            who = st.selectbox("Solved by", ICT_TEAM, index=None, key=f"who-{r['id']}")
            solution = st.text_area("Solution used", key=f"solution-{r['id']}",
                                    placeholder="What was wrong and how you fixed it")
            if st.button("Mark solved", key=f"fix-{r['id']}"):
                if who and solution.strip():
                    r.update(status="closed", fixed_by=who, solution=solution.strip(),
                             closed=datetime.now().isoformat(timespec="seconds"))
                    with path.open("w", newline="", encoding="utf-8") as f:
                        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
                        writer.writeheader()
                        writer.writerows(rows)
                    st.rerun()
                else:
                    st.warning("Choose who solved it and describe the solution.")

    st.subheader("Solved by ICT")
    solved = [{"Problem": r["problem"], "Raised by": r["name"], "Department": r["department"],
               "Raised": show_time(r["id"]), "Solved": show_time(r["closed"]),
               "Solved by": r["fixed_by"], "Solution": r["solution"]}
              for r in rows if r["status"] == "closed"]
    if solved:
        st.dataframe(solved, hide_index=True)

clock()
st.title("ICT Backlog")
board()