# analysis.py
import pandas as pd

# 1. Load the dataset
df = pd.read_csv("metadata.csv", low_memory=False)

# 2. Show basic info
print("Rows and columns:", df.shape)
print("\nFirst few rows:")
print(df.head())

# 3. Check for missing values
print("\nMissing values:")
print(df.isnull().sum().head(10))

# 4. Check data types
print("\nData types:")
print(df.dtypes.head())

# 5. Clean the data
# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['year'] = df['publish_time'].dt.year

# Replace missing titles and abstracts with empty text
df['title'] = df['title'].fillna('')
df['abstract'] = df['abstract'].fillna('')

# Create a word count column
df['abstract_word_count'] = df['abstract'].str.split().apply(len)

print("\nAfter cleaning:")
print(df[['title', 'publish_time', 'year', 'abstract_word_count']].head())

import matplotlib.pyplot as plt
import seaborn as sns

# 6. Publications by year
year_counts = df['year'].value_counts().sort_index()

plt.figure(figsize=(10,5))
sns.barplot(x=year_counts.index, y=year_counts.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# 7. Top Journals
top_journals = df['journal'].fillna("Unknown").value_counts().head(10)

plt.figure(figsize=(8,6))
sns.barplot(y=top_journals.index, x=top_journals.values)
plt.title("Top 10 Journals Publishing COVID-19 Papers")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.show()
