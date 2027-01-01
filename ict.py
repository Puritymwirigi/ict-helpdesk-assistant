import csv
from datetime import datetime
from pathlib import Path
import streamlit as st

path = Path(__file__).parent / "tickets.csv"
rows = []
if path.exists():
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

st.title("ICT Backlog")
waiting = sum(r["status"] == "open" for r in rows)
left, right = st.columns(2)
left.metric("Open", waiting)
right.metric("Closed", len(rows) - waiting)

for i, r in enumerate(rows):
    if r["status"] != "open":
        continue
    days = (datetime.now() - datetime.fromisoformat(r["id"])).days
    st.write(f"{r['place']} | {r['problem']} | {days} days old")
    if st.button("Mark fixed", key=i):
        r["status"] = "closed"
        r["closed"] = datetime.now().isoformat(timespec="seconds")
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
        st.rerun()