import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("airbnb_listings_with_roomtype.csv")
print("Dataset Loaded Successfully!")
print(df.head())

# Basic Information
print("\nBasic Information:")
print(df.info())

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Handling Missing Values (if any)
df['host_name'] = df['host_name'].fillna("Unknown Host")
df['room_type'] = df['room_type'].fillna("Unknown")
df['neighbourhood'] = df['neighbourhood'].fillna("Unknown Area")

print("\nAfter Cleaning Missing Values:")
print(df.isnull().sum())

# ----------- Visualization ------------

# 1. Room Type Distribution
plt.figure(figsize=(7,5))
sns.countplot(data=df, x='room_type')
plt.title("Room Type Distribution")
plt.xlabel("Room Type")
plt.ylabel("Count")
plt.show()

# 2. Neighbourhood Distribution
plt.figure(figsize=(7,5))
sns.countplot(data=df, x='neighbourhood')
plt.title("Listings in Each Neighbourhood")
plt.xlabel("Neighbourhood")
plt.ylabel("Number of Listings")
plt.show()

# 3. Price Distribution
plt.figure(figsize=(7,5))
sns.histplot(df['price'], kde=True)
plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()

# 4. Availability Analysis
plt.figure(figsize=(7,5))
sns.histplot(df['availability_365'], kde=True)
plt.title("Availability (365 Days) Distribution")
plt.xlabel("Availability")
plt.ylabel("Frequency")
plt.show()

# 5. Price vs Minimum Nights
plt.figure(figsize=(7,5))
sns.scatterplot(data=df, x='minimum_nights', y='price')
plt.title("Price vs Minimum Nights")
plt.xlabel("Minimum Nights")
plt.ylabel("Price")
plt.show()

# 6. Price by Room Type
plt.figure(figsize=(7,5))
sns.boxplot(data=df, x='room_type', y='price')
plt.title("Price Variation Across Room Types")
plt.xlabel("Room Type")
plt.ylabel("Price")
plt.show()