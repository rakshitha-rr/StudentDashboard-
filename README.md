# Student Dashboard

A simple Streamlit-based student dashboard demo with features useful for coursework and college admin workflows.

**Key Features:**
- **Dashboard:** Attendance, CGPA, assignments, calendar with clickable monthly events.
- **Profile:** Student details and academic timeline.
- **Grades:** Detailed subject table, grade mapping, SGPA calculation, charts, and transcript CSV download.
- **Registration:** Subject list with codes & max marks, registration form, receipt generation and download.
- **Fee Payment:** Fee breakdown, pay-now input, balance calculation, and downloadable fee receipt.
- **Classroom:** File upload for assignment submission.
- **Resources:** Curated Java learning links (GeeksforGeeks, Oracle, Coursera, etc.).
- **Announcements:** Expandable college notices and events.

Files of interest:
- [Student_Dashboard.py](Student_dashboard/Student_Dashboard.py) — main Streamlit app.

Quick start (local):
1. Create a Python virtualenv (recommended):
```bash
python -m venv .venv
source .venv/Scripts/activate    # Windows: .venv\Scripts\activate
```
2. Install requirements and run:
```bash
pip install streamlit pandas
cd Student_dashboard
streamlit run Student_Dashboard.py
```

Share the app:
- For local temporary sharing, run `ngrok http 8501` (install ngrok separately) and share the generated HTTPS URL.
- For a public deploy, push this repo to GitHub and deploy on Streamlit Community Cloud at https://share.streamlit.io.

Notes and next steps:
- Replace sample data with real backend/data store as needed.
- Add authentication and persistent storage for production use.
- If you want, I can create a `requirements.txt`, push this repo to GitHub, or prepare a Streamlit Cloud deploy.

License: MIT (replace or remove as you prefer)
