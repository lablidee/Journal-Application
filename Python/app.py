import streamlit as st
from datetime import date, time

# App Title 
st.title("📔 My Personal Journal App")

# Home & About
tab1, tab2 = st.tabs(["Journal Entry", "About"])

# HOME TAB 
with tab1:
    st.header("Fill in your daily journal")

    # Name
    name = st.text_input("Enter your name:")

    # Date
    entry_date = st.date_input("Date of Entry:", date.today())

    # Mood
    mood = st.selectbox("How are you feeling today?", ["Happy", "Sad", "Excited", "Tired", "Anxious", "Calm"])

    # Quick Yes/No question
    exercised = st.radio("Did you exercise today?", ["Yes", "No"])

    # Agree to terms
    agree = st.checkbox("I confirm this entry is personal and private")

    # Activities
    activities = st.multiselect("What activities did you do today?", ["Studying", "Gaming", "Reading", "Sports", "Cooking", "Music", "Travel"])

    # Sleep hours
    sleep_hours = st.slider("How many hours did you sleep last night?", 0, 12, 7)

    # Gratitude note
    gratitude = st.text_area("Write one thing you are grateful for today:")

    # Reflection
    reflection = st.text_area("Write a short reflection on your day:")

    # Favorite color
    fav_color = st.color_picker("Pick your favorite color of the day:")

    # Upload photo
    photo = st.file_uploader("Upload a photo for today (optional):", type=["png","jpg","jpeg"])

    # Optional notes
    with st.expander("Optional Notes"):
        extra_notes = st.text_area("Add any extra notes here:")

    # Sidebar topic selection
    sidebar_topic = st.sidebar.selectbox("Pick a focus topic for the day:", ["Study", "Health", "Hobbies", "Mindfulness"])

    # Submit button
    if st.button("Submit Entry"):
        if not agree:
            st.warning("You must confirm the entry is personal and private.")
        else:
            st.success(f"Thank you {name}, your journal entry has been recorded!")

            # 15. Show summary
            st.info("Here’s your journal summary:")
            st.write(f"**Name:** {name}")
            st.write(f"**Date:** {entry_date}")
            st.write(f"**Mood:** {mood}")
            st.write(f"**Exercised Today:** {exercised}")
            st.write(f"**Activities:** {', '.join(activities) if activities else 'None'}")
            st.write(f"**Sleep Hours:** {sleep_hours}")
            st.write(f"**Gratitude:** {gratitude}")
            st.write(f"**Reflection:** {reflection}")
            st.write(f"**Favorite Color:** {fav_color}")
            st.write(f"**Sidebar Focus Topic:** {sidebar_topic}")
            st.write(f"**Extra Notes:** {extra_notes if extra_notes else 'None'}")
            if photo:
                st.image(photo, caption="Your Photo", width=200)

# ABOUT TAB 
with tab2:
    st.header("About This App")
    st.write("**What it does:** Allows users to record daily personal journal entries and reflections interactively.")
    st.write("**Target user:** Students or anyone who wants to track personal thoughts, moods, and habits.")
    st.write("**Inputs collected:** Name, date, mood, activities, sleep hours, gratitude, reflections, favorite color, optional photo.")
    st.write("**Output shown:** A summary of the day's entry, messages, and uploaded photo if available.")