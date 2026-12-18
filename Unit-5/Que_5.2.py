import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Create Student DataFrame (20 Students)

data = {
    "Name": [
        "Rahul", "Aman", "Priya", "Riya", "Karan",
        "Neha", "Arjun", "Sneha", "Vikas", "Pooja",
        "Rohit", "Anjali", "Sumit", "Kavya", "Amit",
        "Nisha", "Varun", "Simran", "Deepak", "Meena"
    ],

    "Python": [
        85, 70, 92, 65, 55, 95, 40, 80, 75, 88,
        60, 90, 45, 78, 82, 68, 72, 96, 50, 86
    ],

    "Java": [
        80, 75, 95, 60, 50, 90, 45, 85, 70, 92,
        65, 88, 55, 80, 78, 72, 68, 94, 48, 84
    ],

    "Maths": [
        90, 65, 88, 70, 60, 98, 42, 75, 80, 85,
        55, 92, 50, 82, 76, 70, 74, 95, 45, 89
    ],

    "Database": [
        78, 80, 94, 68, 52, 92, 48, 82, 72, 90,
        62, 86, 58, 84, 80, 75, 70, 97, 55, 88
    ],

    "Networking": [
        82, 72, 90, 75, 58, 96, 44, 78, 85, 87,
        60, 91, 52, 79, 84, 66, 76, 93, 49, 90
    ]
}

df = pd.DataFrame(data)

print("Student Performance Data:")
print(df)


# Step 2: Calculate Subject Average

subjects = [
    "Python", "Java", "Maths",
    "Database", "Networking"
]

subject_average = df[subjects].mean()

print("\nSubject Average:")
print(subject_average)


# Step 3: Calculate Total and Percentage

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / 5


# Step 4: Assign Grades

def calculate_grade(percentage):

    if percentage >= 90:
        return "A"

    elif percentage >= 80:
        return "B"

    elif percentage >= 70:
        return "C"

    elif percentage >= 60:
        return "D"

    else:
        return "F"


df["Grade"] = df["Percentage"].apply(calculate_grade)

print("\nFinal Student Result:")
print(df)


# Step 5: Grade Distribution

grade_count = df["Grade"].value_counts()

print("\nGrade Distribution:")
print(grade_count)


# ==========================================
# CHART 1: GROUPED / COLORED BAR CHART
# ==========================================

plt.figure(figsize=(10, 6))

bars = plt.bar(
    subject_average.index,
    subject_average.values,
    color=["skyblue", "orange", "lightgreen", "pink", "purple"],
    edgecolor="black"
)

plt.bar_label(bars, fmt="%.2f", padding=3)

plt.title("Average Marks per Subject", fontsize=16)
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.ylim(0, 110)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.legend(
    [bars],
    ["Average Marks"]
)

plt.tight_layout()

plt.savefig("bar_chart.png", dpi=300)

plt.show()


# ==========================================
# CHART 2: PIE CHART
# ==========================================

plt.figure(figsize=(8, 8))

explode = [
    0.1 if grade == grade_count.idxmax() else 0
    for grade in grade_count.index
]

plt.pie(
    grade_count.values,
    labels=grade_count.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=explode,
    shadow=True
)

plt.title("Student Grade Distribution", fontsize=16)

plt.legend(
    title="Grades",
    loc="best"
)

plt.tight_layout()

plt.savefig("pie_chart.png", dpi=300)

plt.show()


# ==========================================
# CHART 3: HISTOGRAM
# ==========================================

plt.figure(figsize=(10, 6))

plt.hist(
    df["Percentage"],
    bins=6,
    edgecolor="black",
    alpha=0.8
)

plt.title("Distribution of Student Percentages", fontsize=16)
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.legend(["Students"])

plt.tight_layout()

plt.savefig("histogram.png", dpi=300)

plt.show()


# Step 6: Final Summary

print("\n========== FINAL REPORT ==========")

print("Total Students:", len(df))

print("Class Average:", round(df["Percentage"].mean(), 2))

print("Highest Percentage:", df["Percentage"].max())

print("Lowest Percentage:", df["Percentage"].min())

print("\nGrade Count:")
print(grade_count)

print("\nCharts Generated Successfully!")

print("1. bar_chart.png")
print("2. pie_chart.png")
print("3. histogram.png")