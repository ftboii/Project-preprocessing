import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# LOAD FINAL DATASET
df = pd.read_csv("data/processed/student_dataset_final.csv")

# =====================================================
# VISUAL 1 — DISTRIBUSI STUDY HOURS
# =====================================================
plt.figure(figsize=(7,5))
sns.histplot(df["Study_Hours"], kde=True, color="steelblue")
plt.title("Distribusi Study Hours")
plt.xlabel("Study Hours")
plt.ylabel("Frequency")
plt.savefig("Visuals/study_hours_distribution.png")
plt.close()

# =====================================================
# VISUAL 2 — DISTRIBUSI FINAL SCORE
# =====================================================
plt.figure(figsize=(7,5))
sns.histplot(df["Final_Score"], kde=True, color="orange")
plt.title("Distribusi Final Score")
plt.xlabel("Final Score")
plt.ylabel("Frequency")
plt.savefig("Visuals/final_score_distribution.png")
plt.close()

# =====================================================
# VISUAL 3 — HEATMAP (NUMERIK SAJA)
# =====================================================
plt.figure(figsize=(12,8))
numeric_df = df.select_dtypes(include=["int64", "float64"])
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("Visuals/correlation_heatmap.png")
plt.close()

# =====================================================
# VISUAL 4 — PAIRPLOT (FITUR UTAMA)
# =====================================================
selected_cols = ["Study_Hours", "Sleep_Hours", "Attendance", "Final_Score"]
sns.pairplot(df[selected_cols])
plt.savefig("Visuals/pairplot_selected_features.png")
plt.close()

# =====================================================
# VISUAL 5 — BOXPLOT: STRESS vs FINAL SCORE
# =====================================================
plt.figure(figsize=(7,5))
sns.boxplot(x=df["Stress_Level"], y=df["Final_Score"], palette="Set2")
plt.title("Pengaruh Stress Level terhadap Final Score")
plt.savefig("Visuals/stress_vs_score_boxplot.png")
plt.close()

# =====================================================
# VISUAL 6 — BAR CHART PERFORMANCE (MENGGUNAKAN CLASS_HIGH/MED/LOW)
# =====================================================
plt.figure(figsize=(7,5))
class_counts = {
    "Low": df["Class_Low"].sum(),
    "Medium": df["Class_Medium"].sum(),
    "High": df["Class_High"].sum()
}
sns.barplot(x=list(class_counts.keys()), y=list(class_counts.values()), palette="viridis")
plt.title("Jumlah Siswa per Performance Class")
plt.ylabel("Count")
plt.savefig("Visuals/performance_class_count.png")
plt.close()

# =====================================================
# VISUAL 7 — ATTENDANCE CATEGORY COUNT
# =====================================================
plt.figure(figsize=(7,5))
sns.countplot(x=df["Attendance_Category"], palette="magma")
plt.title("Attendance Category Distribution")
plt.savefig("Visuals/attendance_category_count.png")
plt.close()

# =====================================================
# VISUAL 8 — SCATTER STUDY HOURS vs FINAL SCORE
# =====================================================
plt.figure(figsize=(7,5))
sns.scatterplot(x=df["Study_Hours"], y=df["Final_Score"], color="teal")
plt.title("Study Hours vs Final Score")
plt.savefig("Visuals/study_vs_score_scatter.png")
plt.close()

print("All visualizations successfully generated in 'Visuals/' folder!")
