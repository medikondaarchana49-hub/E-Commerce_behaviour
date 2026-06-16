import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("dataset/Mall_Customers.csv")

print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nShape:")
print(df.shape)
print("\nMissing Values:")
print(df.isnull().sum())
sns.countplot(x='Gender', data=df)

plt.title("Gender Distribution")
plt.show()
plt.figure(figsize=(8,5))

sns.histplot(df['Age'], bins=20)

plt.title("Age Distribution")

plt.show()
plt.figure(figsize=(8,5))

sns.histplot(df['Annual Income (k$)'], bins=15)

plt.title("Annual Income Distribution")

plt.show()
plt.figure(figsize=(8,5))

sns.histplot(df['Spending Score (1-100)'], bins=15)

plt.title("Customer Spending Score")

plt.show()
plt.figure(figsize=(8,6))

sns.scatterplot(
    x='Annual Income (k$)',
    y='Spending Score (1-100)',
    hue='Gender',
    data=df
)

plt.title("Income vs Spending Score")

plt.show()