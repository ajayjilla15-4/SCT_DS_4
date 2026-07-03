import pandas as pd
import matplotlib.pyplot as plt

# Load first 50,000 rows
df = pd.read_csv("US_Accidents_March23.csv", nrows=50000)

print("Dataset Loaded Successfully!")
print(df.head())

# Convert Start_Time to datetime
df["Start_Time"] = pd.to_datetime(df["Start_Time"])

# Extract Hour
df["Hour"] = df["Start_Time"].dt.hour

plt.figure(figsize=(10,5))
df["Hour"].value_counts().sort_index().plot(kind="bar")
plt.title("Accidents by Hour of the Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.show()

plt.figure(figsize=(10,5))
df["Weather_Condition"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Weather Conditions")
plt.xlabel("Weather")
plt.ylabel("Accidents")
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(10,5))
df["City"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Cities with Most Accidents")
plt.xlabel("City")
plt.ylabel("Accidents")
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(6,6))
df["Severity"].value_counts().sort_index().plot(kind="pie", autopct="%1.1f%%")
plt.title("Accident Severity Distribution")
plt.ylabel("")
plt.show()

plt.figure(figsize=(10,6))
plt.scatter(
    df["Start_Lng"],
    df["Start_Lat"],
    s=1,
    alpha=0.3
)

plt.title("Accident Hotspots")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.show()