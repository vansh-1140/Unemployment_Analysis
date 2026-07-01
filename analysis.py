import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

base_dir = Path(__file__).resolve().parent
csv_path = base_dir / "Unemployment in India.csv"

# Load dataset
try:
    df = pd.read_csv(csv_path)
except FileNotFoundError:
    raise FileNotFoundError(f"Dataset not found at: {csv_path}")

# Remove extra spaces from column names
if df.columns is not None:
    df.columns = df.columns.str.strip()

# Display first 5 rows
print(df.head())

# Dataset information
print(df.info())

# Summary statistics
print(df.describe())

# Average unemployment rate by region
avg_unemployment = df.groupby("Region")["Estimated Unemployment Rate (%)"].mean()

# Top 10 regions with highest unemployment
top10 = avg_unemployment.sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=top10.values, y=top10.index)
plt.title("Top 10 Regions by Average Unemployment Rate")
plt.xlabel("Unemployment Rate (%)")
plt.ylabel("Region")
plt.tight_layout()
plt.savefig(base_dir / "unemployment_analysis.png")
print("Graph saved as unemployment_analysis.png")
