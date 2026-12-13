
import streamlit as st
from datetime import date, datetime

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="NOVA | Personal Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- PREMIUM DESIGN ----------------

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
    border-right: 1px solid #29263b;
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
    color: white;
}

.subtitle {
    color: #a6a1b8;
    font-size: 15px;
    margin-bottom: 25px;
}

.panel {
    background: #151522;
    border: 1px solid #29263b;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 15px;
}

.metric-card {
    background: linear-gradient(135deg, #211b35, #151522);
    border: 1px solid #393052;
    border-radius: 16px;
    padding: 18px;
}

.metric-label {
    color: #aaa4c0;
    font-size: 13px;
}

.metric-value {
    color: white;
    font-size: 27px;
    font-weight: 800;
}

.purple-text {
    color: #a78bfa;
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
}

[data-testid="stChatMessage"] {
    background: #151522;
    border: 1px solid #29263b;
    border-radius: 14px;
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

defaults = {
    "tasks": [],
    "habits": ["Read a book", "Exercise", "Drink enough water"],
    "habit_done": {},
    "study_plans": [],
    "chat_history": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value.copy()

# ---------------- BASIC CHAT RESPONSES ----------------

def nova_reply(message):
    msg = message.lower().strip()

    if any(word in msg for word in ["hello", "hi", "hey"]):
        return "Hello! I'm NOVA, your personal assistant. How can I help you today?"

    elif "your name" in msg:
        return "I'm NOVA, your personal daily life assistant."

    elif "time" in msg:
        return "The current time is " + datetime.now().strftime("%I:%M %p") + "."

    elif "date" in msg or "today" in msg:
        return "Today's date is " + date.today().strftime("%d %B %Y") + "."

    elif "study" in msg:
        return "Let's make a study plan! Choose your subject, divide it into small topics, and take short breaks."

    elif "routine" in msg or "schedule" in msg:
        return "Start with your most important task, make time for studying, and remember to take breaks."

    elif "habit" in msg:
        return "Choose one small habit and practise it consistently. You can track it in the Habit Tracker."

    elif "motivate" in msg or "motivation" in msg:
        return "Progress takes time. Focus on one useful step today instead of worrying about everything at once."

    elif "help" in msg:
        return "I can help you with basic daily planning, study suggestions, habits and time management."

    else:
        return "I'm currently running in basic mode, so I don't understand every question yet. Real AI integration will make me much smarter!"

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## ✦ NOVA")
    st.caption("YOUR PERSONAL AI ASSISTANT")
    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "Home",
            "AI Chat",
            "Daily Routine",
            "Habit Tracker",
            "Study Planner"
        ]
    )

    st.markdown("---")
    st.caption("NOVA VERSION 2.0")
    st.caption("Your day. Your goals. Your progress.")

# ---------------- HOME ----------------

if page == "Home":

    st.markdown('<div class="main-title">Welcome to NOVA ✦</div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="subtitle">Your personal daily life manager. Let’s make today productive.</div>',
        unsafe_allow_html=True
    )

    total = len(st.session_state.tasks)
    completed = sum(1 for t in st.session_state.tasks if t["done"])
    pending = total - completed

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
        <div class="metric-label">TOTAL TASKS</div>
        <div class="metric-value">{total}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
        <div class="metric-label">COMPLETED</div>
        <div class="metric-value">{completed}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
        <div class="metric-label">PENDING</div>
        <div class="metric-value">{pending}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Productivity")
    progress = completed / total if total else 0
    st.progress(progress)
    st.caption(f"{int(progress * 100)}% tasks completed")

    st.markdown("### Quick overview")

    if st.session_state.tasks:
        for task in st.session_state.tasks:
            symbol = "✅" if task["done"] else "⏳"
            st.write(f"{symbol} {task['name']}")
    else:
        st.info("No tasks yet. Add your first task in Daily Routine.")

    st.markdown("### Meet your assistant")
    st.markdown(
        '<div class="panel">✦ NOVA is ready to help you organise your day. Open AI Chat to start a conversation.</div>',
        unsafe_allow_html=True
    )

# ---------------- AI CHAT ----------------

elif page == "AI Chat":

    st.markdown('<div class="main-title">NOVA Chat ✦</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitle">Your personal conversation space.</div>',
        unsafe_allow_html=True
    )

    top1, top2 = st.columns([4, 1])

    with top1:
        st.caption("NOVA BASIC MODE")

    with top2:
        if st.button("Clear Chat", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()

    if not st.session_state.chat_history:
        st.markdown("""
        <div class="panel">
        <h3>How can I help you today?</h3>
        <p>Ask me about studying, daily routines, habits or productivity.</p>
        </div>
        """, unsafe_allow_html=True)

    for chat in st.session_state.chat_history:
        with st.chat_message(chat["role"]):
            st.write(chat["content"])

    prompt = st.chat_input("Message NOVA...")

    if prompt:
        st.session_state.chat_history.append({
            "role": "user",
            "content": prompt
        })

        answer = nova_reply(prompt)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()

# ---------------- DAILY ROUTINE ----------------

elif page == "Daily Routine":

    st.markdown('<div class="main-title">Daily Routine 📅</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Organise your day, one task at a time.</div>', unsafe_allow_html=True)

    with st.form("task_form", clear_on_submit=True):
        task_name = st.text_input("What do you need to do?")
        submitted = st.form_submit_button("＋ Add Task", use_container_width=True)

        if submitted:
            if task_name.strip():
                st.session_state.tasks.append({
                    "name": task_name.strip(),
                    "done": False
                })
                st.rerun()
            else:
                st.warning("Please enter a task.")

    st.markdown("### Your tasks")

    if not st.session_state.tasks:
        st.info("Your task list is empty.")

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
    st.markdown('<div class="subtitle">Build positive daily habits.</div>', unsafe_allow_html=True)

    with st.form("habit_form", clear_on_submit=True):
        new_habit = st.text_input("Add a new habit")
        submitted = st.form_submit_button("＋ Add Habit", use_container_width=True)

        if submitted:
            if new_habit.strip():
                if new_habit.strip() not in st.session_state.habits:
                    st.session_state.habits.append(new_habit.strip())
                    st.rerun()
                else:
                    st.warning("Habit already exists.")
            else:
                st.warning("Enter a habit.")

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

    st.progress(habit_progress)
    st.caption(f"{completed_habits} of {total_habits} habits completed")

# ---------------- STUDY PLANNER ----------------

elif page == "Study Planner":

    st.markdown('<div class="main-title">Study Planner 📚</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Plan your studies and stay organised.</div>', unsafe_allow_html=True)

    with st.form("study_form", clear_on_submit=True):
        subject = st.text_input("Subject")
        topic = st.text_input("Topic or chapter")
        study_date = st.date_input("Study date", value=date.today())

        submitted = st.form_submit_button("＋ Add Study Plan", use_container_width=True)

        if submitted:
            if subject.strip() and topic.strip():
                st.session_state.study_plans.append({
                    "subject": subject.strip(),
                    "topic": topic.strip(),
                    "date": str(study_date)
                })
                st.rerun()
            else:
                st.warning("Enter both subject and topic.")

    st.markdown("### Your study plans")

    if not st.session_state.study_plans:
        st.info("No study plans yet.")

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
    "<center><small style='color:#77718d;'>✦ NOVA — Your day. Your goals. Your progress.</small></center>",
    unsafe_allow_html=True
)
