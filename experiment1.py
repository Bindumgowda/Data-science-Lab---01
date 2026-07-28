import pandas as pd

# Load the dataset
df = pd.read_csv("admission.csv")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Display information about the dataset
print("\nDataset Information:")
df.info()

# Display statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Display data types
print("\nData Types:")
print(df.dtypes)

# Admission Status Count
print("\nAdmission Status Count:")
print(df["Admission_Status"].value_counts())
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Display data types
print("\nData Types:")
print(df.dtypes)

# Admission Status Count
print("\nAdmission Status Count:")
print(df["Admission_Status"].value_counts())
import matplotlib.pyplot as plt

# Bar Chart
status = df["Admission_Status"].value_counts()

status.plot(kind="bar")

plt.title("Admission Status Count")
plt.xlabel("Admission Status")
plt.ylabel("Number of Students")

plt.show()