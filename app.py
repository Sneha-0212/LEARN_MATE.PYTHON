"""
app.py - LearnMate: Smart Study Assistant
=========================================
Main entry point for the Streamlit web application.
Modules included:
1. Home Page
2. Study Planner
3. Assignment Tracker
4. Smart Notes
5. AI Notes Summarizer
6. AI Quiz Generator
7. Study Progress Dashboard
"""

import streamlit as st
import datetime
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for server environments

import database as db
import nlp_engine as nlp
import styles

# -----------------------------------------------------------------------------
# 1. STREAMLIT PAGE CONFIGURATION & INITIALIZATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="LearnMate - Smart Study Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize the SQLite database on startup
db.init_db()

# Inject modern custom CSS
st.markdown(styles.get_custom_css(), unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# 2. SIDEBAR NAVIGATION & STUDENT PROFILE
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("""
        <div class="lm-sidebar-logo">
            <span style="font-size: 2.2rem;">🎓</span>
            <div>
                <h3 class="lm-sidebar-title">LearnMate</h3>
                <p class="lm-sidebar-tagline">Smart Study Assistant</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Active page selector
    menu_options = [
        "🏠 Home",
        "📅 Study Planner",
        "📝 Assignment Tracker",
        "📚 Smart Notes",
        "⚡ AI Summarizer",
        "🎯 AI Quiz Generator",
        "📊 Progress Dashboard"
    ]

    selected_menu = st.radio(
        "Navigation",
        menu_options,
        index=0,
        label_visibility="collapsed"
    )

    st.markdown("---")

    # Quick Snapshot in Sidebar
    stats = db.get_dashboard_stats()
    st.markdown("#### 📌 Quick Overview")
    st.markdown(f"**📚 Subjects:** `{stats['total_subjects']}`")
    st.markdown(f"**⏳ Pending Tasks:** `{stats['pending_tasks']}`")
    st.markdown(f"**📝 Pending Assignments:** `{stats['pending_assignments']}`")
    st.markdown(f"**📑 Saved Notes:** `{stats['total_notes']}`")

    st.markdown("---")
    st.caption("LearnMate v1.0 • Built with Streamlit & SQLite")


# -----------------------------------------------------------------------------
# HELPER: Quick Add Subject Modal / Form
# -----------------------------------------------------------------------------
def render_subject_manager():
    """Renders a collapsible section to manage subjects."""
    with st.expander("⚙️ Manage Subjects (Add / View)"):
        col1, col2 = st.columns([3, 1])
        with col1:
            new_subj = st.text_input("New Subject Name", placeholder="e.g. Machine Learning", key="new_subj_input")
        with col2:
            st.write("")
            st.write("")
            if st.button("➕ Add Subject", use_container_width=True):
                success, msg = db.add_subject(new_subj)
                if success:
                    st.success(msg)
                    st.rerun()
                else:
                    st.error(msg)
        
        current_subjs = db.get_subjects()
        if current_subjs:
            st.caption(f"Currently registered subjects ({len(current_subjs)}): " + ", ".join(current_subjs))


# -----------------------------------------------------------------------------
# MODULE 1: HOME PAGE
# -----------------------------------------------------------------------------
if selected_menu == "🏠 Home":
    st.markdown("""
        <div class="lm-header">
            <h1>LearnMate – Smart Study Assistant</h1>
            <p>Your all-in-one academic planner, intelligent note summarizer, and automated revision partner.</p>
        </div>
    """, unsafe_allow_html=True)

    # Welcome & Introduction
    st.markdown("""
        ### 👋 Welcome to LearnMate!
        As an **Artificial Intelligence and Data Science** student, balancing multiple subjects, assignments,
        and examinations can become overwhelming. **LearnMate** helps you organize your daily study schedules,
        keep track of assignment deadlines, summarize lengthy academic notes, and test your knowledge with AI-generated quizzes.
    """)

    # Quick Stats Ribbon
    st.markdown("#### 📈 Your Academic Snapshot")
    qcol1, qcol2, qcol3, qcol4 = st.columns(4)
    with qcol1:
        st.markdown(f"""
            <div class="lm-metric-card">
                <div class="lm-metric-title">Enrolled Subjects</div>
                <div class="lm-metric-value">{stats['total_subjects']}</div>
                <div class="lm-metric-subtext">Active academic courses</div>
            </div>
        """, unsafe_allow_html=True)
    with qcol2:
        st.markdown(f"""
            <div class="lm-metric-card lm-metric-purple">
                <div class="lm-metric-title">Completed Tasks</div>
                <div class="lm-metric-value">{stats['completed_tasks']} / {stats['total_tasks']}</div>
                <div class="lm-metric-subtext">Study sessions finished</div>
            </div>
        """, unsafe_allow_html=True)
    with qcol3:
        st.markdown(f"""
            <div class="lm-metric-card lm-metric-amber">
                <div class="lm-metric-title">Pending Assignments</div>
                <div class="lm-metric-value">{stats['pending_assignments']}</div>
                <div class="lm-metric-subtext">Deadlines to watch</div>
            </div>
        """, unsafe_allow_html=True)
    with qcol4:
        st.markdown(f"""
            <div class="lm-metric-card lm-metric-green">
                <div class="lm-metric-title">Saved Notes</div>
                <div class="lm-metric-value">{stats['total_notes']}</div>
                <div class="lm-metric-subtext">Study guides stored</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("#### 🚀 Explore Website Modules")

    # Feature grid cards
    fcol1, fcol2, fcol3 = st.columns(3)
    with fcol1:
        st.markdown("""
            <div class="lm-feature-card">
                <div class="lm-feature-icon">📅</div>
                <div class="lm-feature-title">Study Planner</div>
                <div class="lm-feature-desc">Schedule daily study sessions, assign subjects, set specific times, and track your completion progress.</div>
            </div>
        """, unsafe_allow_html=True)
    with fcol2:
        st.markdown("""
            <div class="lm-feature-card">
                <div class="lm-feature-icon">📝</div>
                <div class="lm-feature-title">Assignment Tracker</div>
                <div class="lm-feature-desc">Keep track of upcoming deadlines, update progress from Pending to Submitted, and never miss a due date.</div>
            </div>
        """, unsafe_allow_html=True)
    with fcol3:
        st.markdown("""
            <div class="lm-feature-card">
                <div class="lm-feature-icon">📚</div>
                <div class="lm-feature-title">Smart Notes</div>
                <div class="lm-feature-desc">Create or upload lecture notes by subject, store them securely in SQLite, and access them anytime for revision.</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    fcol4, fcol5, fcol6 = st.columns(3)
    with fcol4:
        st.markdown("""
            <div class="lm-feature-card">
                <div class="lm-feature-icon">⚡</div>
                <div class="lm-feature-title">AI Notes Summarizer</div>
                <div class="lm-feature-desc">Condense lengthy paragraphs into key takeaways and extracted keywords using sentence scoring NLP algorithms.</div>
            </div>
        """, unsafe_allow_html=True)
    with fcol5:
        st.markdown("""
            <div class="lm-feature-card">
                <div class="lm-feature-icon">🎯</div>
                <div class="lm-feature-title">AI Quiz Generator</div>
                <div class="lm-feature-desc">Generate instant multiple-choice questions from your notes, test your retention, and get automatic score grading.</div>
            </div>
        """, unsafe_allow_html=True)
    with fcol6:
        st.markdown("""
            <div class="lm-feature-card">
                <div class="lm-feature-icon">📊</div>
                <div class="lm-feature-title">Progress Dashboard</div>
                <div class="lm-feature-desc">Visualize your academic consistency with Matplotlib charts, completion rates, and subject distributions.</div>
            </div>
        """, unsafe_allow_html=True)


# -------------------------------------------------------------
# MODULE 2: STUDY PLANNER
# -------------------------------------------------------------
elif selected_menu == "📅 Study Planner":
    st.markdown("""
        <div class="lm-header">
            <h1>📅 Study Planner</h1>
            <p>Organize your daily study sessions, assign subjects, and stay on top of your daily goals.</p>
        </div>
    """, unsafe_allow_html=True)

    render_subject_manager()

    subjects = db.get_subjects()
    if not subjects:
        st.warning("Please add at least one subject to begin scheduling study sessions.")
    else:
        # Task Creation Form
        with st.form("add_task_form", clear_on_submit=True):
            st.subheader("➕ Schedule a New Study Task")
            col1, col2 = st.columns([2, 1])
            with col1:
                task_title = st.text_input("Task Description / Goal", placeholder="e.g. Read Chapter 3 on Binary Trees")
            with col2:
                task_subject = st.selectbox("Subject", options=subjects)

            col3, col4 = st.columns(2)
            with col3:
                task_date = st.date_input("Scheduled Date", datetime.date.today())
            with col4:
                task_time = st.time_input("Scheduled Time", datetime.time(10, 0))

            submitted = st.form_submit_button("📅 Add Study Task", use_container_width=True)
            if submitted:
                success, msg = db.add_study_task(task_title, task_subject, task_date, task_time.strftime("%H:%M"))
                if success:
                    st.success(msg)
                    st.rerun()
                else:
                    st.error(msg)

    st.markdown("---")
    st.subheader("📋 Your Study Schedule")

    # Filter selector
    filter_choice = st.radio("Show Tasks:", ["All", "Pending", "Completed"], horizontal=True)
    tasks = db.get_study_tasks(filter_status=filter_choice)

    if not tasks:
        st.info("No study tasks found for the selected filter. Create one above to get started!")
    else:
        for t in tasks:
            is_done = (t["is_completed"] == 1)
            status_badge = '<span class="lm-badge lm-badge-green">✓ Completed</span>' if is_done else '<span class="lm-badge lm-badge-purple">⏳ Pending</span>'
            title_style = f"<s>{t['title']}</s>" if is_done else f"<b>{t['title']}</b>"

            col_a, col_b, col_c, col_d = st.columns([4, 2, 2, 1])
            with col_a:
                st.markdown(f"{status_badge} &nbsp; {title_style}", unsafe_allow_html=True)
                st.caption(f"📖 Subject: **{t['subject']}**")
            with col_b:
                st.markdown(f"🗓️ `{t['schedule_date']}`")
            with col_c:
                st.markdown(f"⏰ `{t['schedule_time']}`")
            with col_d:
                btn_col1, btn_col2 = st.columns(2)
                with btn_col1:
                    toggle_label = "↩️" if is_done else "✅"
                    toggle_help = "Mark Pending" if is_done else "Mark Completed"
                    if st.button(toggle_label, key=f"toggle_{t['id']}", help=toggle_help):
                        db.toggle_task_status(t["id"], t["is_completed"])
                        st.rerun()
                with btn_col2:
                    if st.button("🗑️", key=f"del_task_{t['id']}", help="Delete task"):
                        db.delete_study_task(t["id"])
                        st.rerun()
            st.divider()


# -------------------------------------------------------------
# MODULE 3: ASSIGNMENT TRACKER
# -------------------------------------------------------------
elif selected_menu == "📝 Assignment Tracker":
    st.markdown("""
        <div class="lm-header">
            <h1>📝 Assignment Tracker</h1>
            <p>Keep track of homework, project submissions, and upcoming exam deadlines.</p>
        </div>
    """, unsafe_allow_html=True)

    render_subject_manager()

    subjects = db.get_subjects()
    if not subjects:
        st.warning("Please add at least one subject to manage assignments.")
    else:
        # Add Assignment Form
        with st.form("add_assignment_form", clear_on_submit=True):
            st.subheader("➕ Register New Assignment")
            col1, col2 = st.columns([2, 1])
            with col1:
                asgn_title = st.text_input("Assignment Title", placeholder="e.g. Implement Dijkstra's Algorithm in Python")
            with col2:
                asgn_subject = st.selectbox("Subject", options=subjects)

            col3, col4, col5 = st.columns([1, 1, 1])
            with col3:
                asgn_date = st.date_input("Deadline Date", datetime.date.today() + datetime.timedelta(days=3))
            with col4:
                asgn_time = st.time_input("Deadline Time", datetime.time(23, 59))
            with col5:
                asgn_status = st.selectbox("Status", ["Pending", "In Progress", "Completed"])

            asgn_notes = st.text_area("Submission Instructions / Notes", placeholder="e.g. Upload PDF to university portal before 11:59 PM.")

            submitted = st.form_submit_button("📝 Add Assignment", use_container_width=True)
            if submitted:
                success, msg = db.add_assignment(asgn_title, asgn_subject, asgn_date, asgn_time.strftime("%H:%M"), asgn_status, asgn_notes)
                if success:
                    st.success(msg)
                    st.rerun()
                else:
                    st.error(msg)

    st.markdown("---")
    st.subheader("📋 Tracked Assignments")

    filter_asgn = st.radio("Filter Assignments:", ["All", "Pending", "In Progress", "Completed"], horizontal=True)
    assignments = db.get_assignments(filter_status=filter_asgn)

    if not assignments:
        st.info("No assignments recorded for this filter.")
    else:
        for a in assignments:
            status_classes = {
                "Pending": "lm-badge-amber",
                "In Progress": "lm-badge-blue",
                "Completed": "lm-badge-green"
            }
            badge_class = status_classes.get(a["status"], "lm-badge-blue")
            today_str = datetime.date.today().isoformat()
            is_overdue = (a["deadline_date"] < today_str and a["status"] != "Completed")

            col_x, col_y, col_z = st.columns([4, 2, 2])
            with col_x:
                overdue_tag = ' <span class="lm-badge" style="background-color:#fee2e2;color:#b91c1c;">⚠️ OVERDUE</span>' if is_overdue else ""
                st.markdown(f'<span class="lm-badge {badge_class}">{a["status"]}</span>{overdue_tag} &nbsp; <b>{a["title"]}</b>', unsafe_allow_html=True)
                st.caption(f"Subject: **{a['subject']}**")
                if a["notes"]:
                    st.caption(f"📝 *{a['notes']}*")
            with col_y:
                st.markdown(f"🗓️ **Deadline:** `{a['deadline_date']}`")
                st.markdown(f"⏰ **Time:** `{a['deadline_time']}`")
            with col_z:
                new_st = st.selectbox(
                    "Update Status",
                    ["Pending", "In Progress", "Completed"],
                    index=["Pending", "In Progress", "Completed"].index(a["status"]),
                    key=f"asgn_st_{a['id']}"
                )
                if new_st != a["status"]:
                    db.update_assignment_status(a["id"], new_st)
                    st.rerun()

                if st.button("🗑️ Delete", key=f"del_asgn_{a['id']}"):
                    db.delete_assignment(a["id"])
                    st.rerun()
            st.divider()


# -------------------------------------------------------------
# MODULE 4: SMART NOTES
# -------------------------------------------------------------
elif selected_menu == "📚 Smart Notes":
    st.markdown("""
        <div class="lm-header">
            <h1>📚 Smart Notes</h1>
            <p>Save study notes, upload lecture text files, and organize by subject for rapid revision.</p>
        </div>
    """, unsafe_allow_html=True)

    render_subject_manager()
    subjects = db.get_subjects()

    if not subjects:
        st.warning("Please add a subject first.")
    else:
        tab_create, tab_view = st.tabs(["✍️ Create / Upload Notes", "📖 View Saved Notes"])

        with tab_create:
            st.subheader("📝 New Study Note")

            # Option to upload a .txt file
            uploaded_file = st.file_uploader("Upload a Lecture Note (.txt file)", type=["txt"])
            file_content = ""
            file_name = ""
            if uploaded_file is not None:
                try:
                    file_content = uploaded_file.read().decode("utf-8")
                    file_name = uploaded_file.name.replace(".txt", "").replace("_", " ").title()
                    st.success(f"Loaded content from '{uploaded_file.name}'!")
                except Exception as e:
                    st.error(f"Error reading file: {e}")

            with st.form("save_note_form", clear_on_submit=False):
                col_n1, col_n2 = st.columns([2, 1])
                with col_n1:
                    note_title = st.text_input("Note Title", value=file_name, placeholder="e.g. Introduction to Neural Networks")
                with col_n2:
                    note_subject = st.selectbox("Subject", options=subjects)

                note_body = st.text_area(
                    "Note Content",
                    value=file_content,
                    height=240,
                    placeholder="Type or paste your lecture notes, formulas, definitions, or study material here..."
                )

                submit_note = st.form_submit_button("💾 Save Study Note", use_container_width=True)
                if submit_note:
                    success, msg = db.add_note(note_title, note_subject, note_body)
                    if success:
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)

        with tab_view:
            st.subheader("📚 Saved Study Notes")
            filter_sub = st.selectbox("Filter by Subject", options=["All"] + subjects)
            notes_list = db.get_notes(subject_filter=filter_sub)

            if not notes_list:
                st.info("No saved notes found for this selection. Create or upload one in the 'Create / Upload' tab!")
            else:
                for note in notes_list:
                    with st.expander(f"📖 {note['title']} — [{note['subject']}]"):
                        st.caption(f"Saved on: {note['created_at']}")
                        st.write(note["content"])

                        c1, c2, c3 = st.columns([1, 1, 4])
                        with c1:
                            if st.button("🗑️ Delete Note", key=f"del_note_{note['id']}"):
                                db.delete_note(note["id"])
                                st.rerun()
                        with c2:
                            if st.button("⚡ Summarize", key=f"sum_note_{note['id']}"):
                                st.session_state["summarizer_input_text"] = note["content"]
                                st.info("Note loaded into AI Summarizer! Open '⚡ AI Summarizer' from sidebar.")
                        with c3:
                            if st.button("🎯 Generate Quiz", key=f"quiz_note_{note['id']}"):
                                st.session_state["quiz_input_text"] = note["content"]
                                st.info("Note loaded into Quiz Generator! Open '🎯 AI Quiz Generator' from sidebar.")


# -------------------------------------------------------------
# MODULE 5: AI NOTES SUMMARIZER
# -------------------------------------------------------------
elif selected_menu == "⚡ AI Summarizer":
    st.markdown("""
        <div class="lm-header">
            <h1>⚡ AI Notes Summarizer</h1>
            <p>Condense lengthy study materials, extract key bullet points, and identify crucial keywords using Extractive NLP.</p>
        </div>
    """, unsafe_allow_html=True)

    # Option to quickly load from saved notes
    saved_notes = db.get_notes()
    note_options = ["-- Choose from your saved notes (Optional) --"] + [f"{n['title']} ({n['subject']})" for n in saved_notes]
    selected_saved = st.selectbox("Load from Saved Notes:", note_options)

    default_text = ""
    if selected_saved != "-- Choose from your saved notes (Optional) --":
        idx = note_options.index(selected_saved) - 1
        default_text = saved_notes[idx]["content"]
    elif "summarizer_input_text" in st.session_state:
        default_text = st.session_state["summarizer_input_text"]

    study_text = st.text_area(
        "Paste Study Material Here:",
        value=default_text,
        height=200,
        placeholder="Paste academic paragraphs, chapter excerpts, or lecture notes here..."
    )

    col_s1, col_s2 = st.columns([2, 1])
    with col_s1:
        compression = st.slider("Summary Length Ratio", min_value=0.2, max_value=0.7, value=0.4, step=0.05,
                                help="Lower ratio creates a more compact summary. Higher ratio preserves more details.")
    with col_s2:
        st.write("")
        st.write("")
        generate_btn = st.button("⚡ Generate AI Summary", use_container_width=True)

    if generate_btn:
        if not study_text.strip():
            st.error("Please enter or load some text to summarize.")
        else:
            with st.spinner("Analyzing text using sentence-scoring NLP..."):
                result = nlp.summarize_text(study_text, compression_ratio=compression)

            st.markdown("---")
            # Metric row
            m1, m2, m3 = st.columns(3)
            with m1:
                st.metric("Original Sentences", result["original_sentence_count"])
            with m2:
                st.metric("Summary Sentences", result["summary_sentence_count"])
            with m3:
                st.metric("Word Reduction", f"{result['word_reduction_pct']}%")

            # Extracted Keywords
            st.markdown("#### 🔑 Key Concepts & Keywords")
            if result["keywords"]:
                tags_html = "".join([f'<span class="lm-kw-tag">🏷️ {kw}</span>' for kw in result["keywords"]])
                st.markdown(tags_html, unsafe_allow_html=True)
            else:
                st.caption("No distinct keywords extracted.")

            st.markdown("<br>", unsafe_allow_html=True)

            # Summary Text Card
            st.markdown("#### 📄 Executive Summary")
            st.markdown(f"""
                <div class="lm-card" style="border-left: 5px solid #2563eb;">
                    <p style="font-size: 1.05rem; line-height: 1.6; margin:0; color:#1e293b;">
                        {result['summary']}
                    </p>
                </div>
            """, unsafe_allow_html=True)

            # Important Points
            st.markdown("#### 📌 Key Bullet Points")
            for pt in result["bullet_points"]:
                st.markdown(f"- {pt}")

            with st.expander("ℹ️ How does this NLP Summarizer work? (Viva Explanation)"):
                st.markdown("""
                **Algorithm: Extractive Summarization via Sentence Scoring**
                1. **Tokenization:** Breaks raw text into distinct sentences and words.
                2. **Stopwords Filtering:** Eliminates frequent non-informative words (e.g. *the, is, at, which*).
                3. **Frequency Weighting:** Scores every word by its normalized frequency in the text.
                4. **Sentence Scoring:** Computes the mathematical sum of word frequencies within each sentence, normalized by sentence length to prevent bias.
                5. **Selection & Ordering:** Picks the top highest-scoring sentences according to the compression ratio and re-orders them chronologically for natural readability.
                """)


# -------------------------------------------------------------
# MODULE 6: AI QUIZ GENERATOR
# -------------------------------------------------------------
elif selected_menu == "🎯 AI Quiz Generator":
    st.markdown("""
        <div class="lm-header">
            <h1>🎯 AI Quiz Generator</h1>
            <p>Automatically generate multiple-choice practice quizzes from your study notes to reinforce learning.</p>
        </div>
    """, unsafe_allow_html=True)

    # Option to load text
    saved_notes = db.get_notes()
    note_options = ["-- Choose from your saved notes (Optional) --"] + [f"{n['title']} ({n['subject']})" for n in saved_notes]
    selected_saved = st.selectbox("Load from Saved Notes:", note_options, key="quiz_note_selector")

    default_quiz_text = ""
    if selected_saved != "-- Choose from your saved notes (Optional) --":
        idx = note_options.index(selected_saved) - 1
        default_quiz_text = saved_notes[idx]["content"]
    elif "quiz_input_text" in st.session_state:
        default_quiz_text = st.session_state["quiz_input_text"]

    quiz_text = st.text_area(
        "Paste Study Material to Generate Quiz From:",
        value=default_quiz_text,
        height=180,
        placeholder="Paste your study notes or chapter summary here to generate practice MCQs..."
    )

    qcol1, qcol2 = st.columns([2, 1])
    with qcol1:
        num_q = st.select_slider("Number of Questions", options=[3, 4, 5, 6, 8], value=4)
    with qcol2:
        st.write("")
        st.write("")
        generate_quiz_btn = st.button("🎯 Generate Practice Quiz", use_container_width=True)

    if generate_quiz_btn:
        if not quiz_text.strip():
            st.error("Please provide study notes to generate questions.")
        else:
            with st.spinner("Analyzing text and creating MCQs..."):
                generated = nlp.generate_quiz_questions(quiz_text, num_questions=num_q)
                if not generated:
                    st.warning("Could not extract enough sentences to form a quiz. Please provide longer, informative text.")
                else:
                    st.session_state["active_quiz"] = generated
                    st.session_state["quiz_submitted"] = False
                    st.session_state["user_answers"] = {}
                    st.success(f"Generated {len(generated)} practice questions! Answer them below:")

    # Display Quiz if present in session state
    if "active_quiz" in st.session_state and st.session_state["active_quiz"]:
        quiz_list = st.session_state["active_quiz"]
        st.markdown("---")
        st.subheader("📝 Practice Questions")

        with st.form("quiz_submission_form"):
            user_selections = {}
            for q in quiz_list:
                st.markdown(f"**Question {q['id']}:** {q['question']}")
                user_selections[q['id']] = st.radio(
                    f"Select answer for Question {q['id']}:",
                    options=q["options"],
                    key=f"user_q_{q['id']}",
                    label_visibility="collapsed"
                )
                st.markdown("<br>", unsafe_allow_html=True)

            submit_quiz = st.form_submit_button("🏁 Submit Quiz for Evaluation", use_container_width=True)
            if submit_quiz:
                st.session_state["quiz_submitted"] = True
                st.session_state["user_answers"] = user_selections
                st.rerun()

    # If quiz was submitted, display score and explanations
    if st.session_state.get("quiz_submitted", False) and "active_quiz" in st.session_state:
        quiz_list = st.session_state["active_quiz"]
        user_ans = st.session_state.get("user_answers", {})
        correct_count = 0

        for q in quiz_list:
            if user_ans.get(q["id"]) == q["correct_answer"]:
                correct_count += 1

        total_q = len(quiz_list)
        pct = round((correct_count / total_q) * 100, 1)

        # Performance badge & score card
        if pct >= 80:
            badge_color = "#10b981"
            perf_text = "🎉 Outstanding performance! You've mastered this material."
        elif pct >= 50:
            badge_color = "#3b82f6"
            perf_text = "👍 Good job! Review the explanations below to reinforce key concepts."
        else:
            badge_color = "#f59e0b"
            perf_text = "💡 Keep practicing! Review your notes and try again."

        st.markdown(f"""
            <div class="lm-quiz-score-box">
                <h4 style="margin:0; color:#4338ca;">YOUR QUIZ RESULTS</h4>
                <div class="lm-quiz-score-value">{correct_count} / {total_q}</div>
                <h3 style="margin:0.5rem 0; color:{badge_color};">{pct}% Score</h3>
                <p style="margin:0; color:#475569; font-weight:500;">{perf_text}</p>
            </div>
        """, unsafe_allow_html=True)

        st.subheader("🔍 Detailed Answers & Explanations")
        for q in quiz_list:
            is_correct = (user_ans.get(q["id"]) == q["correct_answer"])
            status_symbol = "✅" if is_correct else "❌"
            card_border = "#10b981" if is_correct else "#ef4444"

            st.markdown(f"""
                <div class="lm-card" style="border-left: 5px solid {card_border};">
                    <b>{status_symbol} Question {q['id']}:</b> {q['question']}<br><br>
                    <b>Your Answer:</b> {user_ans.get(q['id'])}<br>
                    <b>Correct Answer:</b> <span style="color:#15803d; font-weight:700;">{q['correct_answer']}</span>
                    <hr style="margin: 0.8rem 0; border: none; border-top: 1px solid #e2e8f0;">
                    {q['explanation']}
                </div>
            """, unsafe_allow_html=True)


# -------------------------------------------------------------
# MODULE 7: STUDY PROGRESS DASHBOARD
# -------------------------------------------------------------
elif selected_menu == "📊 Progress Dashboard":
    st.markdown("""
        <div class="lm-header">
            <h1>📊 Study Progress Dashboard</h1>
            <p>Visualize your academic consistency, track assignment completion, and monitor subject distribution.</p>
        </div>
    """, unsafe_allow_html=True)

    stats = db.get_dashboard_stats()

    # Metric Cards Row
    mcol1, mcol2, mcol3, mcol4 = st.columns(4)
    with mcol1:
        st.markdown(f"""
            <div class="lm-metric-card">
                <div class="lm-metric-title">Enrolled Subjects</div>
                <div class="lm-metric-value">{stats['total_subjects']}</div>
                <div class="lm-metric-subtext">Active academic subjects</div>
            </div>
        """, unsafe_allow_html=True)
    with mcol2:
        st.markdown(f"""
            <div class="lm-metric-card lm-metric-purple">
                <div class="lm-metric-title">Study Tasks Done</div>
                <div class="lm-metric-value">{stats['completed_tasks']}</div>
                <div class="lm-metric-subtext">{stats['pending_tasks']} tasks remaining</div>
            </div>
        """, unsafe_allow_html=True)
    with mcol3:
        st.markdown(f"""
            <div class="lm-metric-card lm-metric-green">
                <div class="lm-metric-title">Assignments Completed</div>
                <div class="lm-metric-value">{stats['completed_assignments']}</div>
                <div class="lm-metric-subtext">{stats['pending_assignments']} pending submissions</div>
            </div>
        """, unsafe_allow_html=True)
    with mcol4:
        st.markdown(f"""
            <div class="lm-metric-card lm-metric-amber">
                <div class="lm-metric-title">Revision Notes</div>
                <div class="lm-metric-value">{stats['total_notes']}</div>
                <div class="lm-metric-subtext">Knowledge guides saved</div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Matplotlib Charts Section
    st.subheader("📈 Visual Analytics (Matplotlib)")
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.markdown("##### 📌 Study Tasks Completion Status")
        fig1, ax1 = plt.subplots(figsize=(5, 3.5), facecolor='#ffffff')
        task_labels = ['Completed', 'Pending']
        task_counts = [stats['completed_tasks'], stats['pending_tasks']]
        colors1 = ['#3b82f6', '#c4b5fd']

        if sum(task_counts) == 0:
            ax1.text(0.5, 0.5, 'No study tasks scheduled yet', horizontalalignment='center', verticalalignment='center', color='#64748b')
            ax1.axis('off')
        else:
            bars = ax1.bar(task_labels, task_counts, color=colors1, width=0.45)
            ax1.set_ylabel('Number of Tasks', color='#334155', fontsize=10)
            ax1.tick_params(colors='#334155')
            ax1.spines['top'].set_visible(False)
            ax1.spines['right'].set_visible(False)
            ax1.spines['left'].set_color('#cbd5e1')
            ax1.spines['bottom'].set_color('#cbd5e1')
            for bar in bars:
                height = bar.get_height()
                ax1.annotate(f'{height}',
                             xy=(bar.get_x() + bar.get_width() / 2, height),
                             xytext=(0, 3), textcoords="offset points",
                             ha='center', va='bottom', fontweight='bold', color='#1e293b')
        plt.tight_layout()
        st.pyplot(fig1)

    with chart_col2:
        st.markdown("##### 📚 Study Tasks Distribution by Subject")
        fig2, ax2 = plt.subplots(figsize=(5, 3.5), facecolor='#ffffff')
        subject_tasks = stats["subject_tasks"]

        if not subject_tasks:
            ax2.text(0.5, 0.5, 'No subject data available yet', horizontalalignment='center', verticalalignment='center', color='#64748b')
            ax2.axis('off')
        else:
            subj_names = [s["subject"][:16] + ".." if len(s["subject"]) > 16 else s["subject"] for s in subject_tasks]
            subj_counts = [s["task_count"] for s in subject_tasks]
            palette = ['#2563eb', '#7c3aed', '#06b6d4', '#10b981', '#f59e0b', '#ec4899']

            wedges, texts, autotexts = ax2.pie(
                subj_counts,
                labels=subj_names,
                autopct='%1.0f%%',
                colors=palette[:len(subj_names)],
                startangle=140,
                textprops=dict(color="#1e293b", fontsize=9)
            )
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
        plt.tight_layout()
        st.pyplot(fig2)

    # Academic Recommendations & Consistency Tips
    st.markdown("---")
    st.subheader("💡 Smart Study Recommendations for AI & Data Science Students")
    tcol1, tcol2 = st.columns(2)
    with tcol1:
        st.markdown("""
            <div class="lm-card">
                <h5 style="color:#2563eb; margin-top:0;">⏱️ Pomodoro & Active Recall</h5>
                <p style="color:#475569; font-size:0.95rem;">
                    Schedule 25-minute focused study sessions in the <b>Study Planner</b> followed by a 5-minute break.
                    Immediately after reading a topic, test yourself using the <b>AI Quiz Generator</b> to cement concepts into long-term memory.
                </p>
            </div>
        """, unsafe_allow_html=True)
    with tcol2:
        st.markdown("""
            <div class="lm-card">
                <h5 style="color:#7c3aed; margin-top:0;">🎯 Incremental Assignment Progress</h5>
                <p style="color:#475569; font-size:0.95rem;">
                    Break large programming assignments into smaller milestones. Move your tasks from <b>Pending</b> to <b>In Progress</b>
                    at least 48 hours before the deadline to avoid submission rush.
                </p>
            </div>
        """, unsafe_allow_html=True)
