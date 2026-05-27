"""
Analyze the Indian Movies dataset
"""
import pandas as pd
from pathlib import Path

# Load the dataset
csv_path = r"D:\forge\boxoffice-cartel\data_collection\raw_data\indian movies.csv"
df = pd.read_csv(csv_path)

print("=" * 60)
print("📊 INDIAN MOVIES DATASET ANALYSIS")
print("=" * 60)

print(f"\n📈 Total Movies: {len(df):,}")
print(f"\n📋 Columns: {', '.join(df.columns.tolist())}")

# Convert Year to numeric, handling errors
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
df = df.dropna(subset=['Year'])  # Remove rows with invalid years
df['Year'] = df['Year'].astype(int)

print(f"\n📅 Year Range: {df['Year'].min()} - {df['Year'].max()}")

print("\n🌍 Language Distribution:")
lang_counts = df['Language'].value_counts().head(15)
for lang, count in lang_counts.items():
    percentage = (count / len(df)) * 100
    print(f"  {lang:15} : {count:6,} ({percentage:5.2f}%)")

# Telugu and Tamil specific
telugu_count = len(df[df['Language'].str.lower() == 'telugu'])
tamil_count = len(df[df['Language'].str.lower() == 'tamil'])

print(f"\n🎬 Regional Focus:")
print(f"  Telugu (Tollywood): {telugu_count:,} movies")
print(f"  Tamil (Kollywood):  {tamil_count:,} movies")

# Filter for 1990-2024
df_filtered = df[(df['Year'] >= 1990) & (df['Year'] <= 2024)]
telugu_90s = df_filtered[df_filtered['Language'].str.lower() == 'telugu']
tamil_90s = df_filtered[df_filtered['Language'].str.lower() == 'tamil']

print(f"\n📊 1990-2024 Range:")
print(f"  Telugu: {len(telugu_90s):,} movies")
print(f"  Tamil:  {len(tamil_90s):,} movies")

print(f"\n📋 Sample Data:")
print(df.head(3).to_string())

print("\n" + "=" * 60)
