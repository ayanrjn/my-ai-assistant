Python

import streamlit as st

st.set_page_config(
    page_title="My AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 My AI Assistant")
st.subheader("Your personal daily life manager")

st.write("Welcome! Let's make your day more productive.")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a feature",
    ["Home", "Daily Routine", "Habit Tracker", "Study Planner"]
)

if page == "Home":
    st.header("Welcome to your assistant!")
    st.write("Your personal assistant is ready to help.")

elif page == "Daily Routine":
    st.header("📅 Daily Routine")
    task = st.text_input("Add a daily task")

    if st.button("Add Task"):
        if task:
            st.success(f"Task added: {task}")

elif page == "Habit Tracker":
    st.header("🎯 Habit Tracker")
    habit = st.text_input("Enter a habit")

    if st.button("Track Habit"):
        if habit:
            st.success(f"Your habit: {habit}")

elif page == "Study Planner":
    st.header("📚 Study Planner")
    subject = st.text_input("Enter your subject")
    hours = st.number_input("Study hours", min_value=0, max_value=24)

    if st.button("Save Study Plan"):
        st.success(f"{subject}: {hours} hours planned")
