import streamlit as st
import datetime
import json
import os

st.title("📅 Daily To-Do Calendar")

# File to store tasks
FILE_NAME = "tasks.json"

# Load existing tasks
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as f:
        tasks = json.load(f)
else:
    tasks = {}

# Date selector
selected_date = st.date_input("Select a date", datetime.date.today())
date_str = str(selected_date)

# Show existing tasks
existing_task = tasks.get(date_str, "")

# Text area
task_input = st.text_area("Write your tasks for this day:", existing_task)

# Save button
if st.button("Save"):
    tasks[date_str] = task_input
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f)
    st.success("Tasks saved!")

# Monthly Overview
st.subheader("📆 This Month Overview")

current_month = selected_date.strftime("%Y-%m")
for date, task in tasks.items():
    if date.startswith(current_month) and task.strip() != "":
        st.write(f"**{date}**")
        st.write(task)
        st.write("---")
