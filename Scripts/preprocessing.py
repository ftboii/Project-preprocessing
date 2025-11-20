import pandas as pd
from sklearn.preprocessing import StandardScaler

# ===============================
# LOAD RAW DATA
# ===============================
df = pd.read_excel("data/raw/student_learning_dataset.xlsx")

# ===============================
# ONE-HOT ENCODING
# ===============================
df_encoded = pd.get_dummies(df, columns=['Performance_Class'], prefix='Class')

# ===============================
# SCALING NUMERICAL FEATURES
# ===============================
numerical_cols = ['Study_Hours', 'Sleep_Hours', 'Attendance','Past_Score', 'Assignments_Completed','Stress_Level', 'Final_Score']

scaler = StandardScaler()
df_scaled = df_encoded.copy()
df_scaled[numerical_cols] = scaler.fit_transform(df_encoded[numerical_cols])

# ===============================
# SAVE PROCESSED DATASETS
# ===============================
df_encoded.to_csv("data/processed/student_dataset_encoded.csv", index=False)
df_scaled.to_csv("data/processed/student_dataset_scaled.csv", index=False)

print("Preprocessing completed successfully!")
print("Saved encoded & scaled datasets to data/processed/")
