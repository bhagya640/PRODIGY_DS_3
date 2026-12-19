import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("bank.csv", sep=";")

# Display first five rows
print("First five rows:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())
# Age distribution
plt.figure(figsize=(8, 5))
sns.histplot(df['age'], bins=30, kde=True)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.savefig("age_distribution.png")
plt.show()

# Job distribution
plt.figure(figsize=(10, 5))
sns.countplot(data=df, x='job')
plt.title("Job Distribution")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("job_distribution.png")
plt.show()

# Subscription outcome
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x='y')
plt.title("Term Deposit Subscription")
plt.savefig("subscription.png")
plt.show()
# Correlation heatmap
plt.figure(figsize=(10, 6))

numeric_df = df.select_dtypes(include='number')

sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()
# Save analysis report
with open("task3_report.txt", "w") as f:
    f.write("TASK 3 - BANK MARKETING DATA ANALYSIS\n")
    f.write("====================================\n")
    f.write(f"Total records: {len(df)}\n")
    f.write(f"Total columns: {len(df.columns)}\n")
    f.write("\nMissing Values:\n")
    f.write(df.isnull().sum().to_string())
    f.write("\n\nStatistical Summary:\n")
    f.write(df.describe().to_string())

print("Task 3 report saved successfully!")