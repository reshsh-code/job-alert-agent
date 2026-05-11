import streamlit as st
import json
import os

PREFS_FILE = "preferences.json"

def load_prefs():
    if os.path.exists(PREFS_FILE):
        with open(PREFS_FILE, "r") as f:
            return json.load(f)
    return {
        "keyword": "",
        "location": "",
        "preferences": "",
        "email": "",
        "start_hour_est": 6,
        "end_hour_pst": 22
    }

def save_prefs(data):
    with open(PREFS_FILE, "w") as f:
        json.dump(data, f, indent=2)

st.set_page_config(page_title="Job Alert Agent", page_icon="🤖")

st.title("🤖 Job Alert Agent")
st.caption("Set your preferences once. Get matched jobs in your inbox every hour.")

prefs = load_prefs()

st.subheader("Job Preferences")
keyword = st.text_input("Job title / keyword", value=prefs["keyword"], placeholder="e.g. AI Engineer, Python Developer")
location = st.text_input("Location", value=prefs["location"], placeholder="e.g. Vancouver, BC")
preferences = st.text_area("Your skills & preferences", value=prefs["preferences"], placeholder="e.g. Python, AI, junior level, remote ok, no Java")

st.subheader("Alert Settings")
email = st.text_input("Your email", value=prefs["email"], placeholder="you@gmail.com")

col1, col2 = st.columns(2)
with col1:
    start_hour = st.number_input("Start hour (EST)", min_value=0, max_value=23, value=prefs["start_hour_est"])
with col2:
    end_hour = st.number_input("End hour (PST)", min_value=0, max_value=23, value=prefs["end_hour_pst"])

st.divider()

if st.button("Save Preferences", type="primary", use_container_width=True):
    save_prefs({
        "keyword": keyword,
        "location": location,
        "preferences": preferences,
        "email": email,
        "start_hour_est": int(start_hour),
        "end_hour_pst": int(end_hour)
    })
    st.success("Preferences saved! Agent will search every hour during active hours.")

st.divider()
st.subheader("Run Now")
if st.button("Search jobs now", use_container_width=True):
    if not keyword or not email:
        st.error("Please fill in job title and email first!")
    else:
        with st.spinner("Searching jobs and asking Claude..."):
            from scraper import get_jobs
            from agent import filter_jobs_with_claude
            jobs = get_jobs(keyword, location)
            if jobs:
                result = filter_jobs_with_claude(jobs, preferences)
                st.success(f"Found {len(jobs)} jobs!")
                st.markdown(result)
            else:
                st.warning("No jobs found. Try different keywords.")
