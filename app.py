import streamlit as st
import database

# Page settings
st.set_page_config(page_title="Trustora", layout="wide")

# Title
st.title("🧠 Trustora - Life Operating System")

# Sidebar menu
menu = st.sidebar.selectbox(
    "Choose Module",
    [
        "Distraction DNA",
        "Habit Tracker",
        "Blind Spot",
        "Social Energy",
        "Cognitive Load"
    ]
)

# -------------------------------
# Distraction DNA
# -------------------------------
if menu == "Distraction DNA":
    st.header("🧬 Distraction DNA")

    database.create_distraction_table()

    trigger = st.text_input("What distracted you?")

    if st.button("Log Distraction"):
        if trigger != "":
            database.add_distraction(trigger)
            st.success("Distraction saved!")
        else:
            st.warning("Please enter something")

    st.subheader("Your Distractions:")

    data = database.get_distractions()

    if data:
        for d in data:
            st.write("⚡", d[1])
    else:
        st.info("No distractions logged yet")
# -------------------------------
# Habit Tracker (WITH DATABASE)
# -------------------------------
elif menu == "Habit Tracker":
    st.header("🔁 Habit Tracker")

    # Create table if not exists
    database.create_tables()

    habit = st.text_input("Enter habit")

    if st.button("Add Habit"):
        if habit != "":
            database.add_habit(habit)
            st.success("Habit saved!")
        else:
            st.warning("Please enter a habit")

    st.subheader("Your Habits:")

    habits = database.get_habits()

    if habits:
        for h in habits:
            st.write("✔", h[1])
    else:
        st.info("No habits added yet")

# -------------------------------
# Blind Spot
# -------------------------------
elif menu == "Blind Spot":
    st.header("🪞 Blind Spot Journal")

    entry = st.text_area("Write your thoughts")

    if st.button("Save Entry"):
        st.success("Saved!")

# -------------------------------
# Social Energy
# -------------------------------
elif menu == "Social Energy":
    st.header("🎭 Social Energy")

    person = st.text_input("Who did you meet?")
    energy = st.slider("Energy after interaction", 1, 10)

    if st.button("Log Interaction"):
        st.success(f"{person} logged with energy {energy}")

# -------------------------------
# Cognitive Load
# -------------------------------
elif menu == "Cognitive Load":
    st.header("🧠 Cognitive Load")

    load = st.slider("Rate your mental load", 1, 10)

    if st.button("Save Load"):
        st.success(f"Load saved: {load}")