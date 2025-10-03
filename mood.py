import streamlit as st
import pandas as pd
from datetime import date, datetime

# ---------- App Title ----------
st.set_page_config(page_title="Recovery Journal", page_icon="🌱", layout="centered")
st.title("🌱 Daily Journal & Mood Tracker")

# ---------- Initialize session storage ----------
if "journal_entries" not in st.session_state:
    st.session_state.journal_entries = []

# ---------- Journal Form ----------
st.subheader("📝 Log Today's Entry")

with st.form("journal_form"):
    entry_date = st.date_input("Date", date.today())
    mood = st.slider("How do you feel today?", 1, 10, 5, help="1 = Very low, 10 = Excellent")
    cravings = st.radio("Cravings today?", ["None", "Mild", "Moderate", "Severe"])
    notes = st.text_area("Write your thoughts, feelings, or triggers")

    submitted = st.form_submit_button("Save Entry")

    if submitted:
        st.session_state.journal_entries.append({
            "date": entry_date.strftime("%Y-%m-%d"),
            "mood": mood,
            "cravings": cravings,
            "notes": notes,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        })
        st.success("✅ Your entry has been saved!")

# ---------- Display Journal History ----------
if st.session_state.journal_entries:
    st.subheader("📖 Your Journal History")

    df = pd.DataFrame(st.session_state.journal_entries)
    st.dataframe(df[["date", "mood", "cravings", "notes"]].sort_values("date", ascending=False))

    # ---------- Visualization ----------
    st.subheader("📊 Mood Progress Over Time")
    st.line_chart(df.set_index("date")["mood"])
