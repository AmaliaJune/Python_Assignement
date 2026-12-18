# ------------------------------------------------------------
# Teaching activities of four librarians in 2025
# Author: Amalia Juneström
# Date: 2026-12-05
# Python assignment, Module 2.5, Data Steward Certificate Course
# ------------------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# Function: summarize the teaching of one teacher
# ------------------------------------------------------------
def summarize(teacher):
    # Select the rows of one teacher
    rows = data[data["teacher"] == teacher]
    # Sum hours and participants per activity type
    summary = rows.groupby("activity_type")[["hours", "participants"]].sum()
    return summary

# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------

# Read the data file
data = pd.read_excel("teaching_2025_four_teachers.xlsx")

# Convert duration from units of 45 minutes to hours
data["hours"] = data["duration_45min"] * 0.75

# Translate the Swedish activity types into English
translations = {
    "Undervisning": "Teaching",
    "Boka handledare": "One-to-one\nconsultation",
    "Drop-in": "Drop-in",
    "Institutionsbesök": "Department\nvisit",
}
data["activity_type"] = data["activity_type"].replace(translations)

# List of the four teachers
teachers = ["Teacher A", "Teacher B", "Teacher C", "Teacher D"]

# Collect values for the charts
hours_table = {}
per_hour = []

# Loop over all teachers and summarize their teaching
for teacher in teachers:
    summary = summarize(teacher)

    # Participants per hour, only when hours are greater than 0
    summary["participants_per_hour"] = 0.0
    for activity in summary.index:
        hours = summary.loc[activity, "hours"]
        if hours > 0:
            summary.loc[activity, "participants_per_hour"] = summary.loc[activity, "participants"] / hours
        else:
            summary.loc[activity, "participants_per_hour"] = 0.0

    # Print the summary table
    print("\n" + teacher)
    print(summary.round(1).to_string())

    # Store values for the charts
    hours_table[teacher] = summary["hours"]
    total_hours = summary["hours"].sum()
    if total_hours > 0:
        per_hour.append(summary["participants"].sum() / total_hours)
    else:
        per_hour.append(0.0)

# ------------------------------------------------------------
# Charts: two bar charts side by side in one figure
# ------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# Chart 1: grouped bar chart of hours per activity type and teacher
hours_df = pd.DataFrame(hours_table).fillna(0)
hours_df.plot(kind="bar", ax=ax1)
ax1.set_title("Hours per activity type and teacher, 2025")
ax1.set_xlabel("Activity type")
ax1.set_ylabel("Hours")
ax1.tick_params(axis="x", rotation=0)
ax1.legend(title="Teacher")

# Chart 2: bar chart of participants per hour per teacher
ax2.bar(teachers, per_hour)
ax2.set_title("Participants per hour per teacher, 2025")
ax2.set_xlabel("Teacher")
ax2.set_ylabel("Participants per hour")

plt.tight_layout()
plt.show()