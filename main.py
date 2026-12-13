
import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="NOVA | Personal AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- SESSION DATA ----------------

defaults = {
    "page": "Home",
    "user_name": "Ayan",
    "tasks": [],
    "habits": [],
    "notes": [],
    "messages": [],
    "study": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- THEME ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
      radial-gradient(ellipse at 50% -15%, #292044 0%, transparent 45%),
      #090D1B;
    color: #F3F0FA;
}

header[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #0D1120;
    border-right: 1px solid #302747;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.brand {
    font-size: 30px;
    font-weight: 800;
    letter-spacing: 5px;
    color: #C4B5FD;
    text-shadow: 0 0 20px #8B70D655;
}

.brand-sub {
    color: #85829D;
    letter-spacing: 3px;
    font-size: 10px;
}

.welcome {
    padding: 35px;
    border: 1px solid #3B3157;
    border-radius: 24px;
    background:
      radial-gradient(circle at 90% 10%, #59418A44, transparent 40%),
      linear-gradient(120deg, #14182B, #19172D);
    margin-bottom: 25px;
}

.welcome-tag {
    color: #BDA9F4;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
}

.welcome h1 {
    color: #F8F6FF;
    font-size: clamp(30px, 5vw, 45px);
    font-weight: 800;
    margin: 15px 0 8px;
}

.welcome p {
    color: #A6A1BA;
    font-size: 14px;
}

.chat-panel {
    border: 1px solid #3B3157;
    border-radius: 17px;
    padding: 15px;
    background: #111629;
    margin-top: 20px;
}

.section-title {
    font-size: 21px;
    font-weight: 700;
    margin: 28px 0 16px;
}

.feature-card {
    background: linear-gradient(145deg, #171C31, #111629);
    border: 1px solid #302B49;
    border-radius: 17px;
    padding: 19px;
    min-height: 120px;
    transition: all .2s ease;
}

.feature-card:hover {
    border-color: #8B70D6;
    background: #1D1A35;
}

.feature-icon {
    font-size: 25px;
    color: #C4B5FD;
}

.feature-name {
    color: #F4F0FF;
    font-size: 14px;
    font-weight: 700;
    margin-top: 12px;
}

.feature-desc {
    color: #9693AD;
    font-size: 11px;
    margin-top: 5px;
}

.stButton > button {
    background: #211B37;
    color: #E8DEFF;
    border: 1px solid #493B69;
    border-radius: 10px;
    font-weight: 600;
    min-height: 42px;
    transition: all .2s;
}

.stButton > button:hover {
    background: #38295C;
    border-color: #A78BFA;
    color: white;
}

.stTextInput input,
.stTextArea textarea {
    background: #111629;
    color: #F3F0FA;
    border: 1px solid #39314F;
    border-radius: 10px;
}

.stChatInput textarea {
    background: #111629;
}

.plan-card {
    background: linear-gradient(145deg, #19172D, #111629);
    border: 1px solid #40345E;
    border-radius: 18px;
    padding: 23px;
    margin-bottom: 15px;
}

.plan-price {
    font-size: 28px;
    font-weight: 800;
    color: #C4B5FD;
}

.small-muted {
    color: #9290A8;
    font-size: 12px;
}

.status {
    display: inline-block;
    color: #C4B5FD;
    background: #211B37;
    border: 1px solid #493B69;
    border-radius: 20px;
    padding: 6px 12px;
    font-size: 10px;
    letter-spacing: 1px;
}

hr {
    border-color: #29243C;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ---------------- NAVIGATION ----------------

pages = [
    "Home", "AI Chat", "Study Assistant",
    "Image Studio", "Video Studio", "Voice Assistant",
    "Daily Planner", "Task Manager", "Habit Tracker",
    "Notes & Documents", "Web Research", "Translator",
    "Smart Calculator", "Idea Generator",
    "Subscriptions", "Settings"
]

icons = {
    "Home": "⌂",
    "AI Chat": "✧",
    "Study Assistant": "▤",
    "Image Studio": "▧",
    "Video Studio": "▷",
    "Voice Assistant": "♫",
    "Daily Planner": "◷",
    "Task Manager": "✓",
    "Habit Tracker": "◈",
    "Notes & Documents": "▣",
    "Web Research": "⌕",
    "Translator": "文",
    "Smart Calculator": "＋",
    "Idea Generator": "✦",
    "Subscriptions": "♛",
    "Settings": "⚙"
}

def go(page):
    st.session_state.page = page
    st.rerun()

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown(
        '<div class="brand">NOVA</div>'
        '<div class="brand-sub">PERSONAL INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.divider()
    st.caption("WORKSPACE")

    selected = st.radio(
        "Navigation",
        pages,
        index=pages.index(st.session_state.page),
        format_func=lambda x: f"{icons[x]}   {x}",
        label_visibility="collapsed"
    )

    st.session_state.page = selected

    st.divider()
    st.markdown('<span class="status">● BASIC MODE</span>',
                unsafe_allow_html=True)
    st.caption("NOVA Version 5.0")

# ---------------- HOME ----------------

if st.session_state.page == "Home":

    hour = datetime.now().hour

    if hour < 12:
        greeting = "Good morning"
    elif hour < 17:
        greeting = "Good afternoon"
    else:
        greeting = "Good evening"

    name = st.session_state.user_name

    st.markdown(f"""
    <div class="welcome">
      <div class="welcome-tag">✦ YOUR PERSONAL AI ASSISTANT</div>
      <h1>{greeting}, {name}.</h1>
      <p>Welcome back. What would you like to accomplish today?</p>
      <span class="status">● NOVA IS READY</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Ask NOVA anything")

    st.markdown('<div class="chat-panel">', unsafe_allow_html=True)
    prompt = st.chat_input("Ask a question or tell NOVA what you need...")
    st.markdown('</div>', unsafe_allow_html=True)

    if prompt:
        st.session_state.messages.append({
            "role": "user", "content": prompt
        })
        st.session_state.messages.append({
            "role": "assistant",
            "content": "NOVA is currently in basic mode. Connect a real AI model to enable intelligent responses."
        })
        go("AI Chat")

    st.markdown('<div class="section-title">Explore your workspace</div>',
                unsafe_allow_html=True)

    features = [
        ("AI Chat", "✧", "Intelligent conversations"),
        ("Study Assistant", "▤", "Learn and understand"),
        ("Image Studio", "▧", "Create AI images"),
        ("Video Studio", "▷", "Create AI videos"),
        ("Voice Assistant", "♫", "Talk with NOVA"),
        ("Daily Planner", "◷", "Plan your day"),
        ("Task Manager", "✓", "Organise your work"),
        ("Habit Tracker", "◈", "Track your habits"),
        ("Notes & Documents", "▣", "Save your ideas"),
        ("Web Research", "⌕", "Explore information"),
        ("Translator", "文", "Translate languages"),
        ("Smart Calculator", "＋", "Calculate quickly"),
        ("Idea Generator", "✦", "Discover new ideas"),
        ("Settings", "⚙", "Personalise NOVA")
    ]

    for start in range(0, len(features), 2):
        cols = st.columns(2)

        for col, item in zip(cols, features[start:start+2]):
            title, symbol, description = item

            with col:
                st.markdown(f"""
                <div class="feature-card">
                  <div class="feature-icon">{symbol}</div>
                  <div class="feature-name">{title}</div>
                  <div class="feature-desc">{description}</div>
                </div>
                """, unsafe_allow_html=True)

                if st.button("Open " + title, key="open_" + title,
                             use_container_width=True):
                    go(title)

    st.divider()

    if st.button("♛  Explore NOVA Subscriptions",
                 use_container_width=True):
        go("Subscriptions")

# ---------------- AI CHAT ----------------

elif st.session_state.page == "AI Chat":

    st.title("✧ NOVA AI")
    st.caption("Your personal intelligence space")

    st.info("Basic mode: Real AI model integration is not configured yet.")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    prompt = st.chat_input("Message NOVA...")

    if prompt:
        st.session_state.messages.append({
            "role": "user", "content": prompt
        })

        st.session_state.messages.append({
            "role": "assistant",
            "content": "I'm currently running in basic mode. A real AI model connection is required for intelligent answers."
        })
        st.rerun()

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

# ---------------- STUDY ASSISTANT ----------------

elif st.session_state.page == "Study Assistant":

    st.title("Study Assistant")
    st.caption("Your learning workspace")

    subject = st.text_input("Subject")
    topic = st.text_input("Topic")

    if st.button("Save topic"):
        if subject and topic:
            st.session_state.study.append((subject, topic))
            st.success("Saved!")

    for subject, topic in st.session_state.study:
        st.write(f"📘 {subject}: {topic}")

    st.info("AI-powered explanations will be available after model integration.")

# ---------------- CREATIVE TOOLS ----------------

elif st.session_state.page in [
    "Image Studio", "Video Studio", "Voice Assistant"
]:

    st.title(st.session_state.page)

    if st.session_state.page == "Image Studio":
        st.info("AI image generation is not connected yet.")

    elif st.session_state.page == "Video Studio":
        st.info("AI video generation is not connected yet.")

    else:
        st.info("Voice recognition and AI voice responses are not connected yet.")

# ---------------- TASKS ----------------

elif st.session_state.page in ["Daily Planner", "Task Manager"]:

    st.title(st.session_state.page)

    task = st.text_input("Add a new task")

    if st.button("Add task"):
        if task:
            st.session_state.tasks.append({
                "name": task, "done": False
            })
            st.rerun()

    for i, task in enumerate(st.session_state.tasks):
        st.session_state.tasks[i]["done"] = st.checkbox(
            task["name"],
            value=task["done"],
            key=f"task_{i}"
        )

    completed = sum(t["done"] for t in st.session_state.tasks)
    st.caption(f"{completed} / {len(st.session_state.tasks)} completed")

# ---------------- HABITS ----------------

elif st.session_state.page == "Habit Tracker":

    st.title("Habit Tracker")

    habit = st.text_input("New habit")

    if st.button("Add habit"):
        if habit:
            st.session_state.habits.append(habit)
            st.rerun()

    for i, habit in enumerate(st.session_state.habits):
        st.checkbox(habit, key=f"habit_{i}")

# ---------------- NOTES ----------------

elif st.session_state.page == "Notes & Documents":

    st.title("Notes & Documents")

    title = st.text_input("Title")
    content = st.text_area("Write your note")

    if st.button("Save note"):
        if title and content:
            st.session_state.notes.append({
                "title": title, "content": content
            })
            st.success("Note saved!")

    for note in st.session_state.notes:
        with st.expander(note["title"]):
            st.write(note["content"])

# ---------------- RESEARCH ----------------

elif st.session_state.page == "Web Research":

    st.title("Web Research")
    st.info("Live web research integration is not configured yet.")

# ---------------- TRANSLATOR ----------------

elif st.session_state.page == "Translator":

    st.title("Translator")
    st.info("Translation integration is not configured yet.")

# ---------------- CALCULATOR ----------------

elif st.session_state.page == "Smart Calculator":

    st.title("Smart Calculator")

    a = st.number_input("First number", value=0.0)
    b = st.number_input("Second number", value=0.0)

    operation = st.selectbox("Operation", ["+", "-", "×", "÷"])

    if st.button("Calculate"):
        if operation == "+":
            result = a + b
        elif operation == "-":
            result = a - b
        elif operation == "×":
            result = a * b
        else:
            result = "Cannot divide by zero" if b == 0 else a / b

        st.success(f"Result: {result}")

# ---------------- IDEAS ----------------

elif st.session_state.page == "Idea Generator":

    st.title("Idea Generator")
    st.info("AI idea generation will be available after AI integration.")

# ---------------- SUBSCRIPTIONS ----------------

elif st.session_state.page == "Subscriptions":

    st.title("NOVA Membership")
    st.caption("Choose your NOVA experience")

    plans = [
        ("NOVA Basic", "Free", "Essential workspace features."),
        ("NOVA Plus", "₹99 / month", "More productivity features."),
        ("NOVA Pro", "₹299 / month", "Advanced AI experience."),
        ("NOVA Ultra", "₹599 / month", "Premium NOVA experience.")
    ]

    cols = st.columns(2)

    for i, plan in enumerate(plans):
        title, price, description = plan

        with cols[i % 2]:
            st.markdown(f"""
            <div class="plan-card">
              <h3>{title}</h3>
              <div class="plan-price">{price}</div>
              <p class="small-muted">{description}</p>
            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Current plan" if i == 0 else "Coming soon",
                key="plan_" + title,
                disabled=True,
                use_container_width=True
            )

    st.caption("Illustrative prices only. Payment processing is not enabled.")

# ---------------- SETTINGS ----------------

elif st.session_state.page == "Settings":

    st.title("Settings")
    st.caption("Personalise your NOVA experience")

    new_name = st.text_input(
        "Your display name",
        value=st.session_state.user_name
    )

    if st.button("Save profile"):
        clean_name = new_name.strip()

        if clean_name:
            st.session_state.user_name = clean_name
            st.success("Profile updated!")
            st.rerun()
        else:
            st.error("Please enter a name.")

    st.divider()

    st.write("Application: NOVA")
    st.write("Version: 5.0")
    st.write("Theme: Midnight Violet")
    st.write("AI mode: Basic")

    if st.button("Open subscriptions"):
        go("Subscriptions")

# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div style="text-align:center;color:#77728B;font-size:11px">
NOVA • PERSONAL INTELLIGENCE • VERSION 5.0
</div>
""", unsafe_allow_html=True)
    
