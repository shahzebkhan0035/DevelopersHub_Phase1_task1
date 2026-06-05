#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Import libraries
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Iris dataset
iris = sns.load_dataset("iris")

# Display basic information
print("Shape of Dataset:")
print(iris.shape)

print("\nColumn Names:")
print(iris.columns)

print("\nFirst 5 Rows:")
print(iris.head())

# Dataset Information
print("\nDataset Info:")
print(iris.info())

# Summary Statistics
print("\nSummary Statistics:")
print(iris.describe())

# -----------------------------
# Scatter Plot
# -----------------------------
plt.figure(figsize=(8, 6))
sns.scatterplot(
    data=iris,
    x="sepal_length",
    y="sepal_width",
    hue="species"
)
plt.title("Sepal Length vs Sepal Width")
plt.show()

# -----------------------------
# Histograms
# -----------------------------
iris.hist(figsize=(10, 8))
plt.suptitle("Feature Distributions")
plt.show()

# -----------------------------
# Box Plots
# -----------------------------
plt.figure(figsize=(10, 6))
sns.boxplot(data=iris)
plt.title("Box Plot of Iris Features")
plt.show()


# In[ ]:




