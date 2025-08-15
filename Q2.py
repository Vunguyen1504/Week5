import serial
import time
import firebase_admin
from firebase_admin import credentials, db
import pandas as pd
import os

# ==== Firebase Setup ====
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred, {
    "databaseURL": "https://task-5-1-p-aedfd-default-rtdb.firebaseio.com/"
})

# ==== Serial Setup ====
ser = serial.Serial('/dev/cu.usbmodem101', 115200)  # Change to your port
time.sleep(2)  # Wait for Arduino connection

# ==== CSV File Setup ====
csv_filename = "gyro_data.csv"

# If CSV exists, load it; else, create a new DataFrame
if os.path.exists(csv_filename):
    df = pd.read_csv(csv_filename)
else:
    df = pd.DataFrame(columns=["timestamp", "x", "y", "z"])

try:
    while True:
        line = ser.readline().decode('utf-8').strip()
        if line:
            try:
                gx, gy, gz = map(float, line.split(","))
                timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
                data = {
                    "timestamp": timestamp,
                    "x": gx,
                    "y": gy,
                    "z": gz
                }

                # Upload to Firebase
                db.reference("/gyroscope").push(data)
                print("Uploaded:", data)

                # Append to DataFrame
                df = pd.concat([df, pd.DataFrame([data])], ignore_index=True)

                # Save CSV
                df.to_csv(csv_filename, index=False)

            except ValueError:
                print("Invalid data:", line)
except KeyboardInterrupt:
    print("\nStopped by user.")
    ser.close()