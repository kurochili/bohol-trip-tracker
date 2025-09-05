import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Bohol OW Trip Tracker", layout="wide")

# Participants
participants = ["Alice", "Bob", "Charlie", "David"]

# Tasks
tasks = ["Visa Application", "Flight Booking", "Hotel Booking"]

# Essentials checklist
essentials = [
    "Passport",
    "Diving Medical Form",
    "Swimsuit",
    "Travel Insurance",
    "Cash/Credit Card"
]

st.title("🌴 Bohol Island OW Diving Trip - Preparation Tracker")

group_progress = []
progress_data = []  # For visualization

for person in participants:
    st.subheader(f"👤 {person}")

    # Three main tasks
    task_status = {}
    for task in tasks:
        status = st.radio(
            f"{task} Status for {person}",
            ["❌ Not Started", "⏳ In Progress", "✅ Completed"],
            key=f"{person}_{task}"
        )
        task_status[task] = status

    # Essentials checklist
    st.markdown("**Essentials Checklist:**")
    selected_essentials = st.multiselect(
        f"Items packed for {person}",
        essentials,
        key=f"{person}_essentials"
    )

    # Calculate progress
    completed_tasks = sum(1 for v in task_status.values() if v == "✅ Completed")
    completed_essentials = len(selected_essentials)

    total_tasks = len(tasks) + len(essentials)
    progress = (completed_tasks + completed_essentials) / total_tasks

    group_progress.append(progress)
    progress_data.append({"Person": person, "Progress": progress * 100})

    st.progress(progress)
    st.write(f"Progress: {progress*100:.1f}%")
    st.markdown("---")

# Group summary
st.header("📊 Group Overall Readiness")
average_progress = sum(group_progress) / len(group_progress)
st.progress(average_progress)
st.write(f"Group Readiness: {average_progress*100:.1f}%")

# Visualization: Bar chart of individual progress
st.subheader("📈 Individual Progress Overview")
fig = px.bar(
    progress_data,
    x="Person",
    y="Progress",
    text="Progress",
    color="Person",
    title="Individual Preparation Progress (%)",
    range_y=[0, 100]
)
fig.update_traces(texttemplate='%{text:.1f}%', textposition="outside")
st.plotly_chart(fig, use_container_width=True)
