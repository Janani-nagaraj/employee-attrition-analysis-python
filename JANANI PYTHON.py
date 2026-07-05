# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_excel("C:/Users/Panchatcharam/Documents/employee_attrition.xlsx")

# Display first few rows
print(df.head())


# Shape of dataset
print("Shape of dataset:", df.shape)

# Column names
print("\nColumn Names:")
print(df.columns)

# Data types and structure
print("\nDataset Info:")
(df.info())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())


# Missing values
print("Missing values:\n")
print(df.isnull().sum())

# Duplicates
print("Duplicate rows:", df.duplicated().sum())

#Check and fix datatypes
print(df.dtypes)
# Remove duplicates if any
df = df.drop_duplicates()

#Histogram for Age
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(6,4))
sns.histplot(df['Age'], kde=True)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

#Boxplot - Salary
plt.figure()
sns.boxplot(x=df['Salary'])
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.show()


#Value Counts - Attrition
print("Attrition Value Counts:\n")
print(df['Attrition'].value_counts())


#Bar Plot - Attrition
plt.figure()
sns.countplot(x=df['Attrition'])
plt.title("Attrition Count")
plt.xlabel("Attrition")
plt.ylabel("Count")
plt.show()

# Age vs Salary
plt.figure()
sns.scatterplot(x='Age', y='Salary', data=df)
plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()

plt.figure()
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Heatmap")
plt.show()

plt.figure()
sns.boxplot(x='Attrition', y='Salary', data=df)
plt.title("Attrition vs Salary")
plt.xlabel("Attrition")
plt.ylabel("Salary")
plt.show()

# Pairplot with Attrition as category
sns.pairplot(df, hue='Attrition')
plt.show()

# Distribution of Salary
plt.figure()
sns.histplot(df['Salary'], kde=True)
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.show()


# Boxplot for Salary
plt.figure()
sns.boxplot(x=df['Salary'])
plt.title("Salary Boxplot (Outlier Detection)")
plt.xlabel("Salary")
plt.show()


# IQR method
Q1 = df['Salary'].quantile(0.25)
Q3 = df['Salary'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df['Salary'] < lower_bound) | (df['Salary'] > upper_bound)]

print("Number of outliers:", len(outliers))


sns.set(style="whitegrid")

# 1. Age Distribution
plt.figure()
sns.histplot(df['Age'], kde=True)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()


# 2. Salary Distribution (Boxplot)
plt.figure()
sns.boxplot(x=df['Salary'])
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.show()


# 3. Attrition Count
plt.figure()
sns.countplot(x='Attrition', data=df)
plt.title("Employee Attrition Count")
plt.xlabel("Attrition")
plt.ylabel("Number of Employees")
plt.show()


# 4. Age vs Salary (Relationship)
plt.figure()
sns.scatterplot(x='Age', y='Salary', data=df)
plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()
