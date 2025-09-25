import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load metadata.csv
try:
    df = pd.read_csv("metadata.csv")
    print(df.shape)
    print(df.info())
except FileNotFoundError:
    print("metadata.csv not found. Please download from Kaggle.")

# Clean data
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year
df["abstract_length"] = df["abstract"].fillna("").apply(lambda x: len(x.split()))

# Basic analysis
year_counts = df["year"].value_counts().sort_index()
print("Publications per year:")
print(year_counts)

# Visualization: publications by year
plt.figure(figsize=(8,5))
sns.barplot(x=year_counts.index, y=year_counts.values, color="steelblue")
plt.title("Publications by Year")
plt.ylabel("Count")
plt.xlabel("Year")
plt.tight_layout()
plt.show()
