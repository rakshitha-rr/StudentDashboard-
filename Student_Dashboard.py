import streamlit as st
import random
import pandas as pd
import io
import calendar
from datetime import datetime

# --- 0. INITIALIZATION ---
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'otp_sent' not in st.session_state:
    st.session_state.otp_sent = None

# --- 1. SETUP ---
st.set_page_config(page_title="Student Dashboard", layout="wide")

# --- 2. PURPLE + WHITE UI CSS ---
st.markdown("""
<style>

/* ---------- THEME ---------- */
:root {
    --bg: #f5f3ff;
    --card: #ffffff;
    --accent: #7c3aed;
    --accent-light: #a78bfa;
    --text: #1e1b4b;
    --muted: #6b7280;
}

/* ---------- BACKGROUND ---------- */
.stApp {
    background-color: var(--bg);
    color: var(--text);
}

/* ---------- SIDEBAR ---------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #7c3aed, #5b21b6);
    padding: 20px;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

section[data-testid="stSidebar"] img {
    border-radius: 50%;
    display: block;
    margin: auto;
}

/* ---------- NAV ---------- */
.stRadio label {
    padding: 10px;
    border-radius: 8px;
}

.stRadio label:hover {
    background: rgba(255,255,255,0.2);
}

/* ---------- CARDS ---------- */
div[data-testid="stMetric"],
div[data-testid="stContainer"],
div[data-testid="stExpander"] {
    background: var(--card) !important;
    border-radius: 16px !important;
    padding: 20px !important;
    box-shadow: 0 6px 20px rgba(124,58,237,0.1) !important;
    border: 1px solid #e5e7eb !important;
}

/* ---------- METRICS ---------- */
.stMetric {
    text-align: center;
}

.stMetricValue {
    font-size: 28px !important;
    font-weight: bold;
    color: var(--accent) !important;
}

/* ---------- HEADINGS ---------- */
h1 {
    font-size: 32px;
}

h2, h3, h4 {
    color: var(--text) !important;
}

/* ---------- BUTTONS ---------- */
.stButton > button {
    background: var(--accent) !important;
    color: white !important;
    border-radius: 10px !important;
    padding: 10px 15px;
    border: none;
}

.stButton > button:hover {
    background: #6d28d9 !important;
}

/* ---------- CALENDAR ---------- */
table {
    width: 100%;
    border-collapse: collapse;
    text-align: center;
}

th {
    color: var(--muted) !important;
    padding: 10px;
}

td {
    padding: 10px;
    border-radius: 8px;
}

td:hover {
    background: var(--accent-light);
    color: white !important;
}

/* ---------- TABLE ---------- */
thead tr th {
    background: #ede9fe !important;
}

tbody tr {
    background: white;
}

/* ---------- FILE UPLOADER ---------- */
.stFileUploader {
    background: white;
    padding: 15px;
    border-radius: 10px;
}

/* ---------- LINKS ---------- */
a {
    color: var(--accent) !important;
}

/* ---------- EXPANDER ---------- */
details {
    background: white;
    border-radius: 10px;
    padding: 10px;
}

/* ---------- ALERT ---------- */
.stAlert {
    background: #ede9fe !important;
    color: var(--text) !important;
}

/* ---------- MOBILE ---------- */
@media (max-width: 768px) {
    .block-container {
        padding: 10px;
    }
}

</style>
""", unsafe_allow_html=True)

# --- LOGIN SCREEN ---
def login_screen():
    st.title("🎓 Student Portal Login")
    phone = st.text_input("Enter Phone Number")

    if st.button("Send OTP"):
        st.session_state.otp_sent = str(random.randint(100000, 999999))
        st.success(f"OTP generated for demo: {st.session_state.otp_sent}")

    if st.session_state.otp_sent:
        otp = st.text_input("Enter OTP")

        if st.button("Login"):
            if otp == st.session_state.otp_sent:
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Invalid OTP")

# --- MAIN DASHBOARD ---
def main_dashboard():

    with st.sidebar:
        st.image("https://ui-avatars.com/api/?name=Supriya&background=007BFF&color=fff", width=80)
        st.subheader("Supriya")
        st.caption("Student ID: 1NH22CS000")
        st.divider()

        menu = st.radio("Navigation", [
            "Dashboard", "Profile", "Grades", "Registration",
            "Fee Payment", "Classroom", "Resources", "Announcements"
        ])

        if st.button("Logout"):
            st.session_state.logged_in = False
            st.rerun()

    # --- DASHBOARD ---
    if menu == "Dashboard":
        st.title("🚀 Welcome back, Supriya!")
        st.markdown("---")

        m1, m2, m3, m4 = st.columns(4)
        m1.container(border=True).metric("Attendance", "92%")
        m2.container(border=True).metric("CGPA", "8.9")
        m3.container(border=True).metric("Assignments", "12")
        m4.container(border=True).metric("Rank", "Top 5%")

        col_left, col_right = st.columns([2, 1])

        with col_left.container(border=True):
            now = datetime.now()
            month_name = now.strftime("%B")
            year = now.year

            st.subheader(f"📅 {month_name} {year} Calendar")

            cal = calendar.HTMLCalendar(calendar.SUNDAY)
            st.markdown(cal.formatmonth(year, now.month), unsafe_allow_html=True)

            # --- Events for this month (sample data) ---
            events = {
                f"{year}-{now.month:02d}-18": [{
                    "title": "Guest Lecture: AI Ethics",
                    "time": "3:00 PM",
                    "place": "Auditorium A",
                    "desc": "Speaker: Dr. Rao"
                }],
                f"{year}-{now.month:02d}-22": [{
                    "title": "Internship & Career Fair — Day 1",
                    "time": "10:00 AM",
                    "place": "Career Centre",
                    "desc": "Bring updated resumes"
                }],
                f"{year}-{now.month:02d}-23": [{
                    "title": "Internship & Career Fair — Day 2",
                    "time": "10:00 AM",
                    "place": "Career Centre",
                    "desc": "Interviews and company stalls"
                }],
                f"{year}-{now.month:02d}-25": [{
                    "title": "Project Submission Deadline",
                    "time": "11:59 PM",
                    "place": "Submission Portal",
                    "desc": "Final year project reports due"
                }],
                f"{year}-{now.month:02d}-21": [{
                    "title": "Government Holiday: Summer Solstice",
                    "time": "",
                    "place": "",
                    "desc": "Public holiday (example)"
                }]
            }

            # Display clickable events for the shown month
            st.subheader("Events this month")
            events_this_month = {d: e for d, e in events.items()}

            if events_this_month:
                for date_str in sorted(events_this_month.keys()):
                    day = int(date_str.split('-')[2])
                    evs = events_this_month[date_str]
                    label = f"{day} — {evs[0]['title']}"
                    if st.button(label, key=f"evt_{date_str}"):
                        st.session_state.selected_event = date_str

                sel = st.session_state.get('selected_event')
                if sel and sel in events_this_month:
                    st.markdown("---")
                    st.write(f"### Events on {sel}")
                    for ev in events_this_month[sel]:
                        st.write(f"**{ev['title']}**")
                        if ev.get('time'):
                            st.write(f"- Time: {ev['time']}")
                        if ev.get('place'):
                            st.write(f"- Place: {ev['place']}")
                        if ev.get('desc'):
                            st.write(f"- Details: {ev['desc']}")
            else:
                st.info("No events listed for this month.")

            st.info("Midterm Exams: Starts July 1st")

        with col_right.container(border=True):
            st.subheader("Performance")
            st.bar_chart({"Performance": [75, 80, 85, 90]})

    # --- PROFILE ---
    elif menu == "Profile":
        st.header("👤 Student Profile")

        with st.container(border=True):
            col1, col2 = st.columns(2)

            with col1:
                st.write("### Personal Details")
                st.write("**Name:** Supriya")
                st.write("**USN:** 1NH22CS000")
                st.write("**College:** Cambridge Institute of Technology")
                st.write("**Class:** Computer Science & Engineering")

            with col2:
                st.write("### Academic Timeline")
                st.write("**Parent's Name:** Mr. & Mrs. Sharma")
                st.write("**Joining Year:** 2022")
                st.write("**Graduating Year:** 2026")
                st.success("Status: Currently Enrolled")

    # --- GRADES ---
    elif menu == "Grades":
        st.header("Academic Performance")

        # Detailed subject data (example values)
        subjects = [
            {"Subject": "Data Structures", "Credits": 4, "Marks": 92},
            {"Subject": "Java", "Credits": 3, "Marks": 88},
            {"Subject": "Web Tech", "Credits": 3, "Marks": 81},
            {"Subject": "DBMS", "Credits": 3, "Marks": 90},
        ]

        df = pd.DataFrame(subjects)

        def marks_to_grade(m):
            if m >= 90:
                return ("A+", 10)
            if m >= 80:
                return ("A", 9)
            if m >= 70:
                return ("B+", 8)
            if m >= 60:
                return ("B", 7)
            if m >= 50:
                return ("C", 6)
            return ("F", 0)

        df[['Grade', 'Points']] = df['Marks'].apply(lambda m: pd.Series(marks_to_grade(m)))
        df['Weighted'] = df['Credits'] * df['Points']

        # Semester GPA (SGPA)
        sgpa = df['Weighted'].sum() / df['Credits'].sum()

        # Example CGPA history (replace with real data when available)
        sem_history = pd.DataFrame({
            'Semester': [1, 2, 3, 4],
            'CGPA': [7.5, 8.0, 8.5, 8.9]
        }).set_index('Semester')

        # Display
        st.subheader("Subject-wise Performance")
        st.table(df[['Subject', 'Credits', 'Marks', 'Grade', 'Points']])

        c1, c2 = st.columns(2)
        c1.metric("Semester GPA (SGPA)", f"{sgpa:.2f}")
        c2.metric("Current CGPA", f"{sem_history['CGPA'].iloc[-1]:.2f}")

        st.subheader("Marks Distribution")
        st.bar_chart(df.set_index('Subject')['Marks'])

        st.subheader("CGPA History")
        st.line_chart(sem_history)

        # Downloadable transcript
        csv = df[['Subject', 'Credits', 'Marks', 'Grade', 'Points']].to_csv(index=False)
        st.download_button("Download Transcript (CSV)", csv, "transcript.csv", "text/csv")

    # --- REGISTRATION ---
    elif menu == "Registration":
        st.header("Exam Registration")

        # Subjects offered (codes and maximum marks)
        subjects = [
            {"Subject": "Data Structures", "Code": "CS301", "MaxMarks": 100},
            {"Subject": "Java", "Code": "CS302", "MaxMarks": 100},
            {"Subject": "Web Tech", "Code": "CS303", "MaxMarks": 100},
            {"Subject": "DBMS", "Code": "CS304", "MaxMarks": 100},
            {"Subject": "Algorithms", "Code": "CS305", "MaxMarks": 100},
        ]

        df_sub = pd.DataFrame(subjects)
        st.subheader("Available Subjects")
        st.table(df_sub)

        total_marks_all = int(df_sub['MaxMarks'].sum())
        st.write(f"**Total marks if all subjects taken:** {total_marks_all}")

        with st.form("registration_form", border=True):
            name = st.text_input("Student Name", value="Supriya")
            usn = st.text_input("USN", value="1NH22CS000")
            semester = st.selectbox("Semester", [str(i) for i in range(1, 9)], index=6)
            choices = st.multiselect("Select subjects to register", options=df_sub['Subject'].tolist(), default=df_sub['Subject'].tolist())
            confirm = st.checkbox("I confirm the above details are correct")

            submit = st.form_submit_button("Submit Registration")

            if submit:
                if not confirm:
                    st.error("Please confirm the details to submit the registration.")
                elif not choices:
                    st.error("Select at least one subject to register.")
                else:
                    selected_df = df_sub[df_sub['Subject'].isin(choices)].reset_index(drop=True)
                    selected_total = int(selected_df['MaxMarks'].sum())

                    # Build receipt text
                    from datetime import datetime as _dt
                    receipt_lines = []
                    receipt_lines.append("STUDENT REGISTRATION RECEIPT")
                    receipt_lines.append("---------------------------")
                    receipt_lines.append(f"Name: {name}")
                    receipt_lines.append(f"USN: {usn}")
                    receipt_lines.append(f"Semester: {semester}")
                    receipt_lines.append("")
                    receipt_lines.append("Registered Subjects:")
                    for _, r in selected_df.iterrows():
                        receipt_lines.append(f"- {r['Subject']} ({r['Code']}): {r['MaxMarks']} marks")
                    receipt_lines.append("")
                    receipt_lines.append(f"Total Marks: {selected_total}")
                    receipt_lines.append(f"Date: {_dt.now().strftime('%Y-%m-%d %H:%M:%S')}")
                    receipt_text = "\n".join(receipt_lines)

                    st.success("Successfully registered for selected subjects!")
                    # Store receipt in session_state so download button can be rendered outside the form
                    st.session_state['registration_receipt'] = receipt_text

    # --- FEES ---
    # If a registration receipt was created, allow download (must be outside form)
    if st.session_state.get('registration_receipt') and menu == "Registration":
        st.download_button("Download Registration Receipt", data=st.session_state['registration_receipt'], file_name="registration_receipt.txt", mime="text/plain")

    elif menu == "Fee Payment":
        st.header("Fee Status")

        # Fee breakdown (example values)
        fees = [
            {"Item": "Tuition Fee", "Amount": 20000},
            {"Item": "Library Fee", "Amount": 1500},
            {"Item": "Exam Fee", "Amount": 1200},
            {"Item": "Development Fee", "Amount": 800},
            {"Item": "Miscellaneous", "Amount": 500},
        ]

        df_fees = pd.DataFrame(fees)
        st.subheader("Fee Breakdown")
        st.table(df_fees.rename(columns={"Item": "Fee Item", "Amount": "Amount (₹)"}))

        total_fee = int(df_fees['Amount'].sum())
        st.write(f"**Total Fees:** ₹{total_fee}")

        # Payment input
        st.subheader("Make a Payment")
        pay_amount = st.number_input("Enter amount to pay now (₹)", min_value=0, max_value=total_fee, value=0, step=100)

        if st.button("Confirm Payment"):
            if pay_amount <= 0:
                st.error("Enter an amount greater than 0 to proceed with payment.")
            else:
                from datetime import datetime as _dt
                paid = int(pay_amount)
                balance = total_fee - paid

                receipt_lines = []
                receipt_lines.append("FEE PAYMENT RECEIPT")
                receipt_lines.append("-------------------")
                receipt_lines.append(f"Name: Supriya")
                receipt_lines.append(f"USN: 1NH22CS000")
                receipt_lines.append("")
                receipt_lines.append("Fees Paid:")
                receipt_lines.append(f"- Paid Amount: ₹{paid}")
                receipt_lines.append(f"- Total Due: ₹{total_fee}")
                receipt_lines.append(f"- Balance Remaining: ₹{balance}")
                receipt_lines.append("")
                receipt_lines.append(f"Date: {_dt.now().strftime('%Y-%m-%d %H:%M:%S')}")
                receipt_text = "\n".join(receipt_lines)

                st.success(f"Payment of ₹{paid} recorded. Remaining: ₹{balance}.")
                st.session_state['fee_receipt'] = receipt_text

        # Fee receipt download (outside any form)
        if st.session_state.get('fee_receipt'):
            st.download_button("Download Fee Receipt", data=st.session_state['fee_receipt'], file_name="fee_receipt.txt", mime="text/plain")

    # --- CLASSROOM ---
    elif menu == "Classroom":
        st.header("Virtual Classroom")

        with st.form("assignment_form", border=True):
            file = st.file_uploader("Select File")

            if st.form_submit_button("Submit Assignment") and file:
                st.success("Assignment sent to professor!")

    # --- RESOURCES ---
    elif menu == "Resources":
        st.header("📚 Learning Resources")
        st.write("Here are curated Java learning resources covering core to advanced topics:")
        st.markdown("""
- [GeeksforGeeks — Java](https://www.geeksforgeeks.org/java/) — tutorials and practice problems.
- [Oracle Java Tutorials](https://docs.oracle.com/javase/tutorial/) — official Java language and API tutorials.
- [W3Schools — Java Tutorial](https://www.w3schools.com/java/) — concise examples and try-it editor.
- [TutorialsPoint — Java Tutorial](https://www.tutorialspoint.com/java/index.htm) — topic-by-topic reference.
- [JavaTpoint — Java Tutorial](https://www.javatpoint.com/java-tutorial) — examples and interview Qs.
- [Codecademy — Learn Java](https://www.codecademy.com/learn/learn-java) — interactive lessons (free+paid).
- [freeCodeCamp — Java Tutorials](https://www.freecodecamp.org/news/tag/java/) — articles and videos.
- [Coursera — Java Programming (Duke University)](https://www.coursera.org/specializations/java-programming) — structured courses (audit available).
""")
        st.divider()
        st.link_button("Go to Google Classroom", "https://classroom.google.com")

    # --- ANNOUNCEMENTS ---
    elif menu == "Announcements":
        st.header("📢 College Notices")

        with st.expander("Hackathon 2026"):
            st.write("Register by June 15th!")

        with st.expander("Project Submission Deadline"):
            st.write("Final year project reports due: June 25th. Submit via the portal.")

        with st.expander("Guest Lecture: AI Ethics"):
            st.write("June 18th, 3:00 PM in Auditorium A — Speaker: Dr. Rao. All invited.")

        with st.expander("Internship & Career Fair"):
            st.write("Companies visiting June 22-23. Bring updated resumes and portfolio links.")

        with st.expander("Exam Schedule"):
            st.write("Semester exams begin July 1st. Check the academic office for the full schedule.")

# --- RUN ---
if not st.session_state.logged_in:
    login_screen()
else:
    main_dashboard()