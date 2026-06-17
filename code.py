!pip install pandas matplotlib seaborn scikit-learn

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Internship_Selection_Dataset.csv")

print(df.head())

print(df.info())

print(df.isnull().sum())

print(df.describe())

print(df.columns)

df.hist(figsize=(12,10))
plt.show()

plt.figure(figsize=(10,6))
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()

if 'Internship_Eligible' in df.columns:
    count = df['Internship_Eligible'].value_counts()

    plt.figure(figsize=(6,4))
    plt.bar(count.index.astype(str), count.values)
    plt.show()

if 'CGPA' in df.columns and 'Projects' in df.columns:
    plt.figure(figsize=(8,5))
    plt.scatter(df['CGPA'], df['Projects'])
    plt.show()

print("Project Executed Successfully")