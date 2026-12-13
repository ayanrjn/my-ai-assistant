
import streamlit as st
from datetime import date

st.set_page_config(
    page_title="NOVA AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- SESSION STATE ----------
defaults = {
    "page": "Home",
    "messages": [],
    "tasks": [],
    "habits": [],
    "notes": [],
    "study": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
      radial-gradient(ellipse at 80% 0%, #21134b 0%, transparent 38%),
      linear-gradient(135deg, #080b18, #0b1020 55%, #10102a);
    color: #f5f3ff;
}

[data-testid="stSidebar"] {
    background: #090d1b;
    border-right: 1px solid #29234a;
}

[data-testid="stSidebar"] * {
    color: #e8e5ff;
}

.nova-brand {
    font-size: 32px;
    font-weight: 800;
    letter-spacing: 5px;
    color: #c4a7ff;
    text-shadow: 0 0 22px #8b5cf6;
}

.nova-sub {
    color: #8e91ad;
    font-size: 11px;
    letter-spacing: 3px;
}

.hero {
    padding: 35px 28px;
    border: 1px solid #493477;
    border-radius: 22px;
    background: linear-gradient(120deg, #17132e, #171b37 65%, #27164b);
    box-shadow: 0 0 35px #6d28d922;
    margin-bottom: 24px;
}

.hero h1 {
    font-size: clamp(30px, 5vw, 46px);
    font-weight: 800;
    margin: 0;
    color: white;
}

.hero p {
    color: #b6b1d4;
    font-size: 14px;
}

.section-title {
    font-size: 19px;
    font-weight: 700;
    margin: 22px 0 14px;
}

.feature-card {
    background: linear-gradient(145deg, #171b30, #101426);
    border: 1px solid #302b50;
    border-radius: 16px;
    padding: 19px;
    min-height: 125px;
    margin-bottom: 10px;
}

.feature-icon {
    font-size: 26px;
}

.feature-name {
    font-weight: 700;
    font-size: 15px;
    margin-top: 10px;
}

.feature-desc {
    color: #969ab6;
    font-size: 11px;
    margin-top: 5px;
}

.plan-card {
    background: linear-gradient(145deg, #19152f, #111629);
    border: 1px solid #493477;
    border-radius: 18px;
    padding: 22px;
    margin-bottom: 15px;
}

.plan-price {
    color: #c5a6ff;
    font-size: 29px;
    font-weight: 800;
}

.status {
    display: inline-block;
    background: #21183d;
    border: 1px solid #7651b9;
    color: #cdb6ff;
    border-radius: 20px;
    padding: 5px 12px;
    font-size: 11px;
}

.stButton > button {
    background: linear-gradient(100deg, #7138d5, #9b5cf6);
    color: white;
    border: 1px solid #a78bfa;
    border-radius: 11px;
    min-height: 43px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover {
    border-color: white;
    box-shadow: 0 0 18px #8b5cf655;
    color: white;
}

.stTextInput input, .stTextArea textarea {
    background: #11172a;
    color: white;
    border: 1px solid #39345c;
    border-radius: 10px;
}

hr {
    border-color: #292544;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ---------- NAVIGATION ----------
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

with st.sidebar:
    st.markdown('<div class="nova-brand">NOVA</div>', unsafe_allow_html=True)
    st.markdown('<div class="nova-sub">INTELLIGENCE REIMAGINED</div>', unsafe_allow_html=True)
    st.divider()

    st.markdown("### WORKSPACE")

    selected = st.radio(
        "Navigation",
        pages,
        format_func=lambda x: f"{icons[x]}   {x}",
        index=pages.index(st.session_state.page),
        label_visibility="collapsed"
    )

    st.session_state.page = selected

    st.divider()
    st.markdown('<span class="status">● BASIC MODE</span>', unsafe_allow_html=True)
    st.caption("NOVA AI • Version 4.0")

# ---------- HELPERS ----------
def open_page(page):
    st.session_state.page = page
    st.rerun()

def heading(title, description=""):
    st.title(title)
    if description:
        st.caption(description)

# ---------- HOME ----------
if st.session_state.page == "Home":

    st.markdown("""
    <div class="hero">
      <span class="status">✦ YOUR PERSONAL AI ASSISTANT</span>
      <h1>Meet your new intelligence.</h1>
      <p>One workspace. Endless possibilities. Welcome to NOVA.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Explore NOVA")

    feature_list = [
        ("AI Chat", "✧", "Ask anything. Get intelligent answers."),
        ("Study Assistant", "▤", "Learn difficult topics."),
        ("Image Studio", "▧", "Your creative image workspace."),
        ("Video Studio", "▷", "Explore AI video creation."),
        ("Voice Assistant", "♫", "Your voice-powered assistant."),
        ("Daily Planner", "◷", "Organise your day."),
        ("Task Manager", "✓", "Manage your tasks."),
        ("Habit Tracker", "◈", "Build consistent habits."),
        ("Notes & Documents", "▣", "Keep your ideas organised."),
        ("Web Research", "⌕", "Your research workspace."),
        ("Translator", "文", "Language tools."),
        ("Smart Calculator", "＋", "Quick calculations."),
        ("Idea Generator", "✦", "Explore new ideas."),
        ("Settings", "⚙", "Customise your workspace.")
    ]

    for start in range(0, len(feature_list), 2):
        cols = st.columns(2)
        for col, item in zip(cols, feature_list[start:start+2]):
            name, symbol, description = item
            with col:
                st.markdown(f"""
                <div class="feature-card">
                  <div class="feature-icon">{symbol}</div>
                  <div class="feature-name">{name}</div>
                  <div class="feature-desc">{description}</div>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Open " + name, key="home_" + name, use_container_width=True):
                    open_page(name)

    st.divider()
    if st.button("♛  Explore NOVA Subscriptions", use_container_width=True):
        open_page("Subscriptions")

# ---------- AI CHAT ----------
elif st.session_state.page == "AI Chat":
    heading("✧ NOVA AI Chat", "Your intelligent conversation space.")

    st.info("Basic mode: A real AI model connection is not configured yet.")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask NOVA anything...")

    if prompt:
        st.session_state.messages.append({
            "role": "user", "content": prompt
        })

        st.session_state.messages.append({
            "role": "assistant",
            "content": "I'm currently running in basic mode. A real AI model connection is needed for intelligent answers. We'll connect the AI model in a future update."
        })
        st.rerun()

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

# ---------- STUDY ----------
elif st.session_state.page == "Study Assistant":
    heading("Study Assistant", "Your personal learning workspace.")

    subject = st.text_input("Subject")
    topic = st.text_input("Topic to learn")

    if st.button("Save study topic"):
        if subject and topic:
            st.session_state.study.append({
                "subject": subject, "topic": topic
            })
            st.success("Topic saved!")

    for item in st.session_state.study:
        st.write(f"📘 {item['subject']} — {item['topic']}")

    st.info("AI explanations will be available after connecting a real AI model.")

# ---------- IMAGE / VIDEO / VOICE ----------
elif st.session_state.page in [
    "Image Studio", "Video Studio", "Voice Assistant"
]:
    name = st.session_state.page
    heading(name, "Your creative NOVA workspace.")

    if name == "Image Studio":
        st.write("Create and explore AI image tools.")
        st.info("Image generation is not connected yet.")

    elif name == "Video Studio":
        st.write("Explore AI video creation.")
        st.info("Video generation is not connected yet.")

    else:
        st.write("Talk to NOVA using your voice.")
        st.info("Microphone, speech recognition and AI voice response are not connected yet.")

# ---------- DAILY PLANNER / TASKS ----------
elif st.session_state.page in ["Daily Planner", "Task Manager"]:
    heading(st.session_state.page, "Organise your work.")

    task = st.text_input("Add a task")
    if st.button("Add task"):
        if task:
            st.session_state.tasks.append({
                "task": task, "done": False
            })
            st.rerun()

    for i, item in enumerate(st.session_state.tasks):
        checked = st.checkbox(item["task"], value=item["done"], key=f"task_{i}")
        st.session_state.tasks[i]["done"] = checked

    st.caption(f"{sum(x['done'] for x in st.session_state.tasks)} of {len(st.session_state.tasks)} tasks completed.")

# ---------- HABITS ----------
elif st.session_state.page == "Habit Tracker":
    heading("Habit Tracker", "Track the habits you want to build.")

    habit = st.text_input("Add a habit")
    if st.button("Save habit"):
        if habit:
            st.session_state.habits.append(habit)
            st.rerun()

    for h in st.session_state.habits:
        st.checkbox(h, key="habit_" + h)

# ---------- NOTES ----------
elif st.session_state.page == "Notes & Documents":
    heading("Notes & Documents", "Your personal notebook.")

    title = st.text_input("Note title")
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

# ---------- RESEARCH ----------
elif st.session_state.page == "Web Research":
    heading("Web Research", "Your research workspace.")
    st.info("Live web research will require a search integration.")

# ---------- TRANSLATOR ----------
elif st.session_state.page == "Translator":
    heading("Translator", "Language workspace.")
    st.info("Translation service is not connected yet.")

# ---------- CALCULATOR ----------
elif st.session_state.page == "Smart Calculator":
    heading("Smart Calculator", "Perform basic calculations.")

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

# ---------- IDEA GENERATOR ----------
elif st.session_state.page == "Idea Generator":
    heading("Idea Generator", "Explore your next big idea.")
    st.info("AI-powered idea generation will be enabled after the AI connection.")

# ---------- SUBSCRIPTIONS ----------
elif st.session_state.page == "Subscriptions":
    heading("NOVA Subscriptions", "Choose the experience you want.")

    plans = [
        ("NOVA Basic", "Free", "Basic workspace and limited tools."),
        ("NOVA Plus", "₹99/month", "More productivity features."),
        ("NOVA Pro", "₹299/month", "Advanced AI features."),
        ("NOVA Ultra", "₹599/month", "Premium NOVA experience.")
    ]

    cols = st.columns(2)

    for i, (name, price, description) in enumerate(plans):
        with cols[i % 2]:
            st.markdown(f"""
            <div class="plan-card">
              <h3>{name}</h3>
              <div class="plan-price">{price}</div>
              <p style="color:#aaaec6">{description}</p>
            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Current plan" if i == 0 else "Coming soon",
                key="plan_" + name,
                disabled=True,
                use_container_width=True
            )

    st.caption("Illustrative proposed prices only. Payments and subscriptions are not active.")

# ---------- SETTINGS ----------
elif st.session_state.page == "Settings":
    heading("Settings", "Manage your NOVA workspace.")

    st.write("**Application:** NOVA")
    st.write("**Version:** 4.0")
    st.write("**Theme:** Futuristic Dark")
    st.write("**AI status:** Basic mode")

    if st.button("Open Subscriptions"):
        open_page("Subscriptions")

    if st.button("Clear temporary app data"):
        for key in defaults:
            st.session_state[key] = defaults[key]
        st.rerun()

# ---------- FOOTER ----------
st.divider()
st.markdown(
    "<center style='color:#77758f;font-size:11px'>"
    "NOVA AI • INTELLIGENCE REIMAGINED • 2026"
    "</center>",
    unsafe_allow_html=True
                )
    
