import pandas as pd
import matplotlib.pyplot as plt

# Task 1: Load Data From a TEXT File
df = pd.read_csv("temperature.txt")  # reading text file like CSV

print("First 10 rows of dataset:")
print(df.head(10))

# Task 2: Data Cleaning

print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Fill missing temperature values using mean
df["Temperature"].fillna(df["Temperature"].mean(), inplace=True)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])


# Task 3: Line Plot
plt.figure(figsize=(8,5))
plt.plot(df["Date"], df["Temperature"], marker='o', color='blue')
plt.title("Temperature Variation Over Time")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.savefig("line_plot.png")
plt.close()


# Task 4: Bar Chart (Group by Day)

df["Day"] = df["Date"].dt.day

plt.figure(figsize=(8,5))
plt.bar(df["Day"], df["Temperature"], color='green')
plt.title("Temperature by Day")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.savefig("bar_chart.png")
plt.close()

print("\nPlots saved as 'line_plot.png' and 'bar_chart.png'.")
