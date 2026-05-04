# # ============================================
# ComProg1 Lab 6 - NumPy & Pandas
# Student: Alexandra Almario
# ID: 250963
# ============================================

import numpy as np
import pandas as pd

STUDENT_NAME = "Alexandra Almario"
STUDENT_ID = 250963

# -------------------------------
# Activity 1: Random Array with Mean & Std Dev
# -------------------------------
print("\n=== Activity 1 Output ===")
np.random.seed(STUDENT_ID)
data = np.random.randint(1, STUDENT_ID % 100 + 50, size=10)
print(f"{STUDENT_NAME}'s Array:", data)
print("Mean:", np.mean(data), "Std Dev:", np.std(data))

# -------------------------------
# Activity 2: Matrix Row & Column Sums
# -------------------------------
print("\n=== Activity 2 Output ===")
np.random.seed(STUDENT_ID)
matrix = np.random.randint(1, STUDENT_ID % 50 + 20, size=(3,4))
print(f"{STUDENT_NAME}'s Matrix:\n", matrix)
print("Row sums:", np.sum(matrix, axis=1))
print("Column sums:", np.sum(matrix, axis=0))

# -------------------------------
# Activity 3: 3D Array & Slice
# -------------------------------
print("\n=== Activity 3 Output ===")
np.random.seed(STUDENT_ID)
arr3d = np.random.randint(0, STUDENT_ID % 20 + 10, size=(3,3,3))
print(f"{STUDENT_NAME}'s 3D Array:\n", arr3d)
print("Slice[:, 1,:]:\n", arr3d[:, 1, :])

# -------------------------------
# Activity 4: Conditional Filtering
# -------------------------------
print("\n=== Activity 4 Output ===")
np.random.seed(STUDENT_ID)
x = np.random.randint(1, STUDENT_ID % 100 + 50, size=10)
filtered = x[(x > STUDENT_ID % 50) & (x < STUDENT_ID % 100)]
print(f"{STUDENT_NAME}'s Original:", x)
print("Filtered subset:", filtered)

# -------------------------------
# Activity 5: Matrix Product & Determinant
# -------------------------------
print("\n=== Activity 5 Output ===")
np.random.seed(STUDENT_ID)
A = np.random.randint(1, STUDENT_ID % 50 + 20, size=(2,2))
B = np.random.randint(1, STUDENT_ID % 50 + 20, size=(2,2))
print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("A @ B:\n", A @ B)
print("Determinant of A:", np.linalg.det(A))

# -------------------------------
# Activity 6: Sine & Cosine of Angles
# -------------------------------
print("\n=== Activity 6 Output ===")
angles = np.linspace(0, 2*np.pi, 8)
print(f"{STUDENT_NAME}'s Angles:", angles)
print("Sine:", np.sin(angles))
print("Cosine:", np.cos(angles))

# -------------------------------
# Activity 7: Modify 4x4 Array
# -------------------------------
print("\n=== Activity 7 Output ===")
np.random.seed(STUDENT_ID)
arr = np.random.randint(1, STUDENT_ID % 50 + 20, size=(4,4))
arr[::2, ::2] = 0
print(f"{STUDENT_NAME}'s Modified 4x4 Array:\n", arr)

# -------------------------------
# Activity 8: Pass/Fail Grades
# -------------------------------
print("\n=== Activity 8 Output ===")
np.random.seed(STUDENT_ID)
scores = np.random.randint(0, STUDENT_ID % 100 + 50, 10)
grades = np.where(scores >= STUDENT_ID % 70, 'Pass', 'Fail')
print(f"{STUDENT_NAME}'s Scores:", scores)
print("Grades:", grades)

# -------------------------------
# Activity 9: Flatten & Transpose
# -------------------------------
print("\n=== Activity 9 Output ===")
np.random.seed(STUDENT_ID)
arr = np.random.randint(1, STUDENT_ID % 50 + 20, size=(3,4))
print("Original array:\n", arr)
print("Flattened:", arr.flatten())
print("Transposed:\n", arr.T)

# -------------------------------
# Activity 10: Replace Even Numbers
# -------------------------------
print("\n=== Activity 10 Output ===")
np.random.seed(STUDENT_ID)
arr = np.random.randint(1, STUDENT_ID % 50 + 20, (3,3))
arr[arr % 2 == 0] = -1
print("Array with conditional replacements:\n", arr)

# -------------------------------
# Activity 11: Create DataFrame
# -------------------------------
print("\n=== Activity 11 Output ===")
df_data = pd.DataFrame({
    "Name": [STUDENT_NAME]*5,
    "Score": np.random.randint(50, 100, 5),
    "YearsCodePro": np.random.randint(1, 10, 5)
})
print(df_data)
df_data.to_csv('outputs/activity11.csv', index=False)

# -------------------------------
# Activity 12: Group by EdLevel
# -------------------------------
print("\n=== Activity 12 Output ===")
df_ed = pd.DataFrame({
    "EdLevel": ["Bachelor", "Master", "PhD", "Bachelor", "Master"],
    "ConvertedComp": np.random.randint(20000, 100000, 5)
})
print(df_ed.groupby("EdLevel")["ConvertedComp"].mean())
df_ed.to_csv('outputs/activity12.csv', index=False)

# -------------------------------
# Activity 13: Sort by Compensation
# -------------------------------
print("\n=== Activity 13 Output ===")
df_country = pd.DataFrame({
    "Country": ["Philippines", "USA", "Japan", "Germany", "India"],
    "ConvertedComp": np.random.randint(30000, 120000, 5)
})
print(df_country.sort_values("ConvertedComp", ascending=False))
df_country.to_csv('outputs/activity13.csv', index=False)

# -------------------------------
# Activity 14: Filter by YearsCodePro
# -------------------------------
print("\n=== Activity 14 Output ===")
df_filter = df_data[df_data["YearsCodePro"] > 5]
print(df_filter)
df_filter.to_csv('outputs/activity14.csv', index=False)

# -------------------------------
# Activity 15: Categorize Compensation
# -------------------------------
print("\n=== Activity 15 Output ===")
bins = [0, 30000, 60000, 90000, 120000]
labels = ["Low", "Medium", "High", "Very High"]
df_country["CompCategory"] = pd.cut(df_country["ConvertedComp"], bins=bins, labels=labels)
print(df_country)
df_country.to_csv('outputs/activity15.csv', index=False)

# -------------------------------
# Activity 16: Log Transformation
# -------------------------------
print("\n=== Activity 16 Output ===")
df_country["LogComp"] = np.log(df_country["ConvertedComp"])
print(df_country)
df_country.to_csv('outputs/activity16.csv', index=False)

# -------------------------------
# Activity 17: Correlation Matrix
# -------------------------------
print("\n=== Activity 17 Output ===")

# Create a DataFrame with YearsCodePro and ConvertedComp
df_corr = pd.DataFrame({
    "YearsCodePro": np.random.randint(0, STUDENT_ID % 20 + 10, 5),
    "ConvertedComp": np.random.randint(40000, 150000, 5)
})
corr_matrix = df_corr.corr()
print(corr_matrix)
corr_matrix.to_csv("outputs/activity17.csv")



# -------------------------------
# Activity 18: Grouped Aggregation
# -------------------------------
print("\n=== Activity 18 Output ===")

# Create a DataFrame with EdLevel and ConvertedComp
df_group = pd.DataFrame({
    "EdLevel": ["Bachelor", "Master", "PhD", "Bachelor", "Master"],
    "ConvertedComp": np.random.randint(40000, 150000, 5)
})

# Calculate mean, median, and standard deviation for each EdLevel
summary = df_group.groupby("EdLevel")["ConvertedComp"].agg(["mean", "median", "std"]).reset_index()
print(summary)

# Save to CSV
summary.to_csv("outputs/activity18.csv", index=False)



# -------------------------------
# Activity 19: Add HighPay Column
# -------------------------------
print("\n=== Activity 19 Output ===")
threshold = 60000
df_country["HighPay"] = np.where(df_country["ConvertedComp"] > threshold, "Yes", "No")
print(df_country)
df_country.to_csv('outputs/activity19.csv', index=False)

# -------------------------------
# Activity 20: Group by Country
# -------------------------------
print("\n=== Activity 20 Output ===")

# Create a DataFrame with Country and ConvertedComp
df_country = pd.DataFrame({
    "Country": ["Philippines", "USA", "UK", "Canada", "Germany"],
    "ConvertedComp": np.random.randint(40000, 150000, 5)
})

# Group by Country and calculate mean and max
grouped = df_country.groupby("Country")["ConvertedComp"].agg(["mean", "max"])
print(grouped)

# Save to CSV
grouped.to_csv("outputs/activity20.csv")



# ============================================
# Additional Exercise: Programming Language Growth Analysis
# Student: Alexandra Almario
# ID: 250963
# Assigned Language: Swift (963 % 10 = 3)
# ============================================

# Step 1: Load dataset
df_lang = pd.read_csv("Most Popular Programming Languages.csv")

# Step 2: Sort language columns alphabetically (excluding Month)
languages = sorted([col for col in df_lang.columns if col != "Month"])
assigned_index = STUDENT_ID % 10
assigned_language = languages[assigned_index]

print("\n=== Additional Exercise Output ===")
print("Assigned Language:", assigned_language)

# Step 3: Convert Month column to datetime
df_lang["Month"] = pd.to_datetime(df_lang["Month"])

# Step 4: Extract time-series for assigned language
lang_series = df_lang[assigned_language]

# Step 5: Compute month-to-month growth rate
growth_rate = lang_series.pct_change() * 100
print("Month-to-Month Growth Rate (first 5):\n", growth_rate.head())

# Step 6: Rolling statistics (12-month window)
rolling_mean = lang_series.rolling(window=12).mean()
rolling_std = lang_series.rolling(window=12).std()

# Step 7: Classify growth phases
phase = np.where(growth_rate > 5, "Growth",
         np.where(growth_rate < -5, "Decline", "Stable"))
df_phases = pd.DataFrame({"Month": df_lang["Month"], "Phase": phase})

# Step 8: Statistical summaries
print("Descriptive Statistics:\n", lang_series.describe())
overall_growth = ((lang_series.iloc[-1] - lang_series.iloc[0]) / lang_series.iloc[0]) * 100
print("Overall Growth %:", overall_growth)
print("Phase Counts:\n", pd.Series(phase).value_counts())

# Save outputs
lang_series.to_csv("outputs/additional_swift_series.csv", index=False)
growth_rate.to_csv("outputs/additional_swift_growth.csv", index=False)
df_phases.to_csv("outputs/additional_swift_phases.csv", index=False)
