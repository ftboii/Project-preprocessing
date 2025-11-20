import pandas as pd

# LOAD SCALED DATA
df_scaled = pd.read_csv("data/processed/student_dataset_scaled.csv")

# FEATURE CREATION
df_scaled["Study_Efficiency"] = df_scaled["Final_Score"] / df_scaled["Study_Hours"]
df_scaled["Stress_Adjusted_Performance"] = df_scaled["Final_Score"] / df_scaled["Stress_Level"]
df_scaled["Assignments_Per_Hour"] = df_scaled["Assignments_Completed"] / df_scaled["Study_Hours"]
df_scaled["Sleep_Study_Ratio"] = df_scaled["Sleep_Hours"] / df_scaled["Study_Hours"]

# Attendance Category (based on original attendance)
df_original = pd.read_excel("data/raw/student_learning_dataset.xlsx")
df_scaled["Attendance_Category"] = pd.cut(
    df_original["Attendance"],
    bins=[0, 70, 85, 100],
    labels=["Low", "Medium", "High"]
)

# Interaction feature
df_scaled["Learning_Interaction"] = df_original["Study_Hours"] * df_original["Assignments_Completed"]

# SAVE FINAL DATASET
df_scaled.to_csv("data/processed/student_dataset_final.csv", index=False)

print("Feature engineering completed successfully!")
print("Saved final dataset to data/processed/student_dataset_final.csv")
