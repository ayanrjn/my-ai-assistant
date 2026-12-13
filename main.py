
import streamlit as st
from datetime import date, datetime

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="NOVA AI",
    page_icon="✨",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

defaults = {
    "page": "Home",
    "tasks": [],
    "habits": [],
    "study_plans": [],
    "chat_history": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: #0D0B14;
    color: white;
}
[data-testid="stSidebar"] {
    background: #171321;
}
h1, h2, h3 {
    color: #FFFFFF !important;
}
p, label {
    color: #D0C5DF;
}
.stButton button {
    background: #7545B5;
    color: white;
    border: 1px solid #9665D1;
    border-radius: 12px;
    min-height: 45px;
    width: 100%;
}
.stButton button:hover {
    background: #9665D1;
    color: white;
}
.card {
    background: #1B1627;
    border: 1px solid #382B4B;
    border-radius: 15px;
    padding: 18px;
    margin-bottom: 12px;
}
.hero {
    background: linear-gradient(120deg,#291A40,#171222);
    border: 1px solid #8054B5;
    border-radius: 18px;
    padding: 24px;
    margin-bottom: 20px;
}
.plan {
    background: #1B1627;
    border: 1px solid #594071;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 15px;
}
.small {
    color: #B7A8CA;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- NAVIGATION ----------------

def go(page):
    st.session_state.page = page

pages = [
    "Home",
    "AI Chat",
    "Study Assistant",
    "Image Studio",
    "Video Studio",
    "Voice Assistant",
    "Daily Planner",
    "Task Manager",
    "Habit Tracker",
    "Notes & Documents",
    "Web Research",
    "Translator",
    "Smart Calculator",
    "Idea Generator",
    "Subscriptions",
    "Settings"
]

with st.sidebar:
    st.markdown("# ✨ NOVA")
    st.caption("YOUR PERSONAL AI ASSISTANT")
    st.divider()

    for p in pages:
        if st.button(
            p,
            key="nav_" + p,
            use_container_width=True
        ):
            go(p)

    st.divider()
    st.caption("NOVA AI • VERSION 3.0")

page = st.session_state.page

# ---------------- HOME DASHBOARD ----------------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to NOVA ✨</h1>
        <p>Your personal AI assistant.</p>
        <p class="small">
        Think smarter. Learn faster. Organise better.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Ask NOVA anything")

    if st.button("💬 Open AI Chat"):
        go("AI Chat")
        st.rerun()

    st.divider()
    st.subheader("All Features")

    features = [
        ("💬", "AI Chat"),
        ("🎓", "Study Assistant"),
        ("🎨", "Image Studio"),
        ("🎬", "Video Studio"),
        ("🎙️", "Voice Assistant"),
        ("📅", "Daily Planner"),
        ("✅", "Task Manager"),
        ("🔥", "Habit Tracker"),
        ("📝", "Notes & Documents"),
        ("🌐", "Web Research"),
        ("🌍", "Translator"),
        ("🧮", "Smart Calculator"),
        ("💡", "Idea Generator"),
        ("⚙️", "Settings")
    ]

    cols = st.columns(2)

    for i, (emoji, name) in enumerate(features):
        with cols[i % 2]:
            if st.button(
                f"{emoji}  {name}",
                key="feature_" + name
            ):
                go(name)
                st.rerun()

    st.divider()
    st.subheader("Today's Overview")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown(
            f"""<div class="card">
            <h2>{len(st.session_state.tasks)}</h2>
            <p>Tasks created</p></div>""",
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            f"""<div class="card">
            <h2>{len(st.session_state.habits)}</h2>
            <p>Active habits</p></div>""",
            unsafe_allow_html=True
        )

    st.divider()

    if st.button("👑  SUBSCRIPTIONS"):
        go("Subscriptions")
        st.rerun()

# ---------------- AI CHAT ----------------

elif page == "AI Chat":

    st.title("💬 NOVA AI Chat")
    st.caption("Your intelligent conversation space")

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    prompt = st.chat_input("Message NOVA...")

    if prompt:
        st.session_state.chat_history.append({
            "role": "user",
            "content": prompt
        })

        reply = (
            "I'm currently running in basic mode. "
            "A real AI model connection is needed for "
            "advanced reasoning and general questions. "
            "We will add that integration in a future update."
        )

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            st.write(reply)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": reply
        })

    if st.button("Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

# ---------------- SUBSCRIPTIONS ----------------

elif page == "Subscriptions":

    st.title("👑 NOVA Subscriptions")
    st.write("Choose the plan that suits your needs.")

    plans = [
        {
            "name": "NOVA Basic",
            "price": "FREE",
            "description": "Start your NOVA experience.",
            "features": [
                "Basic AI features",
                "Daily Planner",
                "Habit Tracker",
                "Study Planner",
                "Basic notes"
            ]
        },
        {
            "name": "NOVA Plus",
            "price": "₹99 / month",
            "description": "More possibilities for everyday users.",
            "features": [
                "Higher AI usage limits",
                "Advanced study assistance",
                "Image generation allowance",
                "Personalised planning",
                "Saved chat history"
            ]
        },
        {
            "name": "NOVA Pro",
            "price": "₹299 / month",
            "description": "A more powerful AI experience.",
            "features": [
                "Higher AI usage limits",
                "Advanced reasoning",
                "More image generation",
                "Video generation allowance",
                "Voice assistant features"
            ]
        },
        {
            "name": "NOVA Ultra",
            "price": "₹599 / month",
            "description": "The advanced NOVA experience.",
            "features": [
                "Highest available usage limits",
                "Advanced creative tools",
                "Larger storage allowance",
                "Extended personalisation",
                "Priority support"
            ]
        }
    ]

    for plan in plans:
        st.markdown(
            f"""<div class="plan">
            <h2>{plan['name']}</h2>
            <h1>{plan['price']}</h1>
            <p>{plan['description']}</p>
            </div>""",
            unsafe_allow_html=True
        )

        for feature in plan["features"]:
            st.write("✓ " + feature)

        if plan["name"] == "NOVA Basic":
            st.info("Basic plan")
        else:
            st.button(
                "Upgrade to " + plan["name"],
                key="upgrade_" + plan["name"],
                disabled=True
            )

        st.divider()

    st.caption(
        "Plans and prices are proposed examples. "
        "Payments are not enabled yet."
    )

# ---------------- DAILY PLANNER ----------------

elif page == "Daily Planner":

    st.title("📅 Daily Planner")

    task = st.text_input("What do you want to do today?")

    if st.button("Add to planner"):
        if task:
            st.session_state.tasks.append(task)
            st.success("Added successfully!")

    for i, task in enumerate(st.session_state.tasks):
        st.write(f"{i+1}. {task}")

# ---------------- TASK MANAGER ----------------

elif page == "Task Manager":

    st.title("✅ Task Manager")

    task = st.text_input("Enter a new task")

    if st.button("Create Task"):
        if task:
            st.session_state.tasks.append(task)
            st.success("Task created!")

    for task in st.session_state.tasks:
        st.write("• " + task)

# ---------------- HABIT TRACKER ----------------

elif page == "Habit Tracker":

    st.title("🔥 Habit Tracker")

    habit = st.text_input("Enter a habit")

    if st.button("Add Habit"):
        if habit:
            st.session_state.habits.append(habit)
            st.success("Habit added!")

    for habit in st.session_state.habits:
        st.checkbox(habit, key="habit_" + habit)

# ---------------- STUDY ASSISTANT ----------------

elif page == "Study Assistant":

    st.title("🎓 Study Assistant")
    st.write("Your learning workspace.")

    subject = st.text_input("Subject")
    topic = st.text_input("Topic to study")

    if st.button("Add Study Topic"):
        if subject and topic:
            st.session_state.study_plans.append(
                f"{subject}: {topic}"
            )
            st.success("Study topic added!")

    for item in st.session_state.study_plans:
        st.write("📚 " + item)

    st.info(
        "Advanced AI explanations and question solving "
        "will be added after connecting an AI model."
    )

# ---------------- FUTURE FEATURE PAGES ----------------

elif page in [
    "Image Studio",
    "Video Studio",
    "Voice Assistant",
    "Notes & Documents",
    "Web Research",
    "Translator",
    "Smart Calculator",
    "Idea Generator"
]:

    st.title(page)
    st.write("Welcome to your NOVA workspace.")

    st.info(
        "This feature's interface will be developed "
        "in a future update. Some features require "
        "external AI services."
    )

    if page == "Smart Calculator":
        a = st.number_input("First number")
        b = st.number_input("Second number")

        operation = st.selectbox(
            "Operation",
            ["Addition", "Subtraction", "Multiplication", "Division"]
        )

        if st.button("Calculate"):
            if operation == "Addition":
                st.write(a + b)
            elif operation == "Subtraction":
                st.write(a - b)
            elif operation == "Multiplication":
                st.write(a * b)
            elif operation == "Division":
                if b != 0:
                    st.write(a / b)
                else:
                    st.error("Cannot divide by zero.")

# ---------------- SETTINGS ----------------

elif page == "Settings":

    st.title("⚙️ NOVA Settings")

    st.subheader("Appearance")
    st.write("Dark Premium Theme")

    st.subheader("Account")
    st.write("Account management will be added later.")

    st.subheader("Subscription")
    if st.button("View Subscription Plans"):
        go("Subscriptions")
        st.rerun()

    st.caption("NOVA AI • Your personal assistant")
    
