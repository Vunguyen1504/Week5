import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("gyro_data.csv")

# Ensure numeric data
df['x'] = pd.to_numeric(df['x'], errors='coerce')
df['y'] = pd.to_numeric(df['y'], errors='coerce')
df['z'] = pd.to_numeric(df['z'], errors='coerce')

# Remove NaN rows
df.dropna(inplace=True)

# Set timestamp as index (optional)
df['timestamp'] = pd.to_datetime(df['timestamp'])
df.set_index('timestamp', inplace=True)

# 1. Plot X axis
plt.figure(figsize=(10, 5))
plt.plot(df.index, df['x'], label='X-axis', color='r')
plt.title("Gyroscope X-axis Readings")
plt.xlabel("Time")
plt.ylabel("Rotation (°/s)")
plt.grid(True)
plt.show()

# 2. Plot Y axis
plt.figure(figsize=(10, 5))
plt.plot(df.index, df['y'], label='Y-axis', color='g')
plt.title("Gyroscope Y-axis Readings")
plt.xlabel("Time")
plt.ylabel("Rotation (°/s)")
plt.grid(True)
plt.show()

# 3. Plot Z axis
plt.figure(figsize=(10, 5))
plt.plot(df.index, df['z'], label='Z-axis', color='b')
plt.title("Gyroscope Z-axis Readings")
plt.xlabel("Time")
plt.ylabel("Rotation (°/s)")
plt.grid(True)
plt.show()

# 4. Combined plot
plt.figure(figsize=(10, 5))
plt.plot(df.index, df['x'], label='X-axis', color='r')
plt.plot(df.index, df['y'], label='Y-axis', color='g')
plt.plot(df.index, df['z'], label='Z-axis', color='b')
plt.title("Gyroscope XYZ Readings")
plt.xlabel("Time")
plt.ylabel("Rotation (°/s)")
plt.legend()
plt.grid(True)
plt.show()
