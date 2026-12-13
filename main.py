Python

import streamlit as st
from datetime import date

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="My AI Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- DESIGN / CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #09090f;
    color: #f5f3ff;
}

[data-testid="stSidebar"] {
    background: #11111c;
    border-right: 1px solid #28243b;
}

h1, h2, h3 {
    color: #ffffff;
}

p, label {
    color: #c5c1d6;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 5px;
}

.subtitle {
    color: #a6a1b8;
    font-size: 15px;
    margin-bottom: 25px;
}

.purple-text {
    color: #a78bfa;
}

.panel {
    background: #151522;
    border: 1px solid #29263b;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 15px;
}

.metric-card {
    background: linear-gradient(135deg, #1c1930, #151522);
    border: 1px solid #393052;
    border-radius: 16px;
    padding: 18px;
}

.metric-label {
    color: #aaa4c0;
    font-size: 13px;
}

.metric-value {
    color: #ffffff;
    font-size: 27px;
    font-weight: 800;
    margin-top: 5px;
}

div.stButton > button {
    background: #8056e8;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    min-height: 42px;
}

div.stButton > button:hover {
    background: #956ff5;
    color: white;
    border: none;
}

input, textarea {
    background-color: #171725 !important;
    color: white !important;
}

.stProgress > div > div > div {
    background-color: #9b7aff;
}

footer {
    visibility: hidden;
}

@media (max-width: 600px) {
    .main-title {
        font-size: 27px;
    }
    .panel {
        padding: 14px;
    }
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION DATA ----------------

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "habits" not in st.session_state:
    st.session_state.habits = ["Read a book", "Exercise", "Drink enough water"]

if "habit_done" not in st.session_state:
    st.session_state.habit_done = {}

if "study_plans" not in st.session_state:
    st.session_state.study_plans = []

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## ✦ NOVA")
    st.caption("YOUR PERSONAL AI ASSISTANT")
    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        ["Home", "Daily Routine", "Habit Tracker", "Study Planner"],
        label_visibility="visible"
    )

    st.markdown("---")
    st.caption("PERSONAL ASSISTANT")
    st.caption("Version 1.0")

# ---------------- HOME ----------------

if page == "Home":

    st.markdown('<div class="main-title">Welcome back! ✨</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitle">Your personal daily life manager. Let’s make today productive.</div>',
        unsafe_allow_html=True
    )

    total_tasks = len(st.session_state.tasks)
    completed_tasks = sum(1 for task in st.session_state.tasks if task["done"])
    pending_tasks = total_tasks - completed_tasks

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">TOTAL TASKS</div>
            <div class="metric-value">{total_tasks}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">COMPLETED</div>
            <div class="metric-value">{completed_tasks}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">PENDING</div>
            <div class="metric-value">{pending_tasks}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Your productivity")
    progress = completed_tasks / total_tasks if total_tasks else 0
    st.progress(progress)
    st.caption(f"{int(progress * 100)}% of your tasks completed")

    st.markdown("### Quick overview")

    if st.session_state.tasks:
        for i, task in enumerate(st.session_state.tasks):
            symbol = "✅" if task["done"] else "⏳"
            st.write(f"{symbol} {task['name']}")
    else:
        st.info("You haven't added any tasks yet. Visit Daily Routine to get started.")

    st.markdown("---")
    st.caption(f"Today is {date.today().strftime('%A, %d %B %Y')}")

# ---------------- DAILY ROUTINE ----------------

elif page == "Daily Routine":

    st.markdown('<div class="main-title">Daily Routine 📅</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Organise your day, one task at a time.</div>', unsafe_allow_html=True)

    with st.form("task_form", clear_on_submit=True):
        task_name = st.text_input("What do you need to do?", placeholder="e.g. Complete homework")
        submitted = st.form_submit_button("＋ Add task", use_container_width=True)

        if submitted:
            if task_name.strip():
                st.session_state.tasks.append({
                    "name": task_name.strip(),
                    "done": False
                })
                st.rerun()
            else:
                st.warning("Please enter a task first.")

    st.markdown("### Your tasks")

    if not st.session_state.tasks:
        st.info("Your task list is empty. Add your first task above.")
    else:
        for i, task in enumerate(st.session_state.tasks):
            col1, col2 = st.columns([5, 1])

            with col1:
                checked = st.checkbox(
                    task["name"],
                    value=task["done"],
                    key=f"task_{i}"
                )
                st.session_state.tasks[i]["done"] = checked

            with col2:
                if st.button("🗑️", key=f"delete_task_{i}"):
                    st.session_state.tasks.pop(i)
                    st.rerun()

# ---------------- HABIT TRACKER ----------------

elif page == "Habit Tracker":

    st.markdown('<div class="main-title">Habit Tracker 🎯</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Small habits can make a big difference.</div>', unsafe_allow_html=True)

    with st.form("habit_form", clear_on_submit=True):
        new_habit = st.text_input("Add a new habit", placeholder="e.g. Study for 30 minutes")
        submitted = st.form_submit_button("＋ Add habit", use_container_width=True)

        if submitted:
            if new_habit.strip():
                if new_habit.strip() not in st.session_state.habits:
                    st.session_state.habits.append(new_habit.strip())
                    st.rerun()
                else:
                    st.warning("This habit already exists.")
            else:
                st.warning("Please enter a habit.")

    st.markdown("### Today's habits")

    today_key = str(date.today())
    completed_habits = 0

    for i, habit in enumerate(st.session_state.habits):
        key = f"{today_key}_{i}"
        checked = st.checkbox(
            habit,
            value=st.session_state.habit_done.get(key, False),
            key=f"habit_{key}"
        )
        st.session_state.habit_done[key] = checked

        if checked:
            completed_habits += 1

        if st.button("Remove", key=f"remove_habit_{i}"):
            st.session_state.habits.pop(i)
            st.rerun()

    total_habits = len(st.session_state.habits)
    habit_progress = completed_habits / total_habits if total_habits else 0

    st.markdown("### Daily progress")
    st.progress(habit_progress)
    st.caption(f"{completed_habits} out of {total_habits} habits completed")

# ---------------- STUDY PLANNER ----------------

elif page == "Study Planner":

    st.markdown('<div class="main-title">Study Planner 📚</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Plan your studies and stay organised.</div>', unsafe_allow_html=True)

    with st.form("study_form", clear_on_submit=True):
        subject = st.text_input("Subject", placeholder="e.g. Mathematics")
        topic = st.text_input("Topic or chapter", placeholder="e.g. Algebra")
        study_date = st.date_input("Study date", value=date.today())

        submitted = st.form_submit_button("＋ Add study plan", use_container_width=True)

        if submitted:
            if subject.strip() and topic.strip():
                st.session_state.study_plans.append({
                    "subject": subject.strip(),
                    "topic": topic.strip(),
                    "date": str(study_date)
                })
                st.rerun()
            else:
                st.warning("Please enter both subject and topic.")

    st.markdown("### Your study plans")

    if not st.session_state.study_plans:
        st.info("No study plans yet. Add your first plan above.")
    else:
        for i, plan in enumerate(st.session_state.study_plans):
            st.markdown(f"""
            <div class="panel">
                <b class="purple-text">{plan['subject']}</b><br>
                {plan['topic']}<br>
                <small>📅 {plan['date']}</small>
            </div>
            """, unsafe_allow_html=True)

            if st.button("Remove plan", key=f"delete_plan_{i}"):
                st.session_state.study_plans.pop(i)
                st.rerun()

# ---------------- FOOTER ----------------

st.markdown("---")
st.markdown(
    "<center><small style='color:#77718d;'>✦ Your day. Your goals. Your progress.</small></center>",
    unsafe_allow_html=True
        )

