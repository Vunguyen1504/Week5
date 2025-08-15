import firebase_admin
from firebase_admin import credentials, db
import random, time
from datetime import datetime

# Firebase setup
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred, {
    "databaseURL": "https://task-5-1-p-aedfd-default-rtdb.firebaseio.com/"
})

# Reference for DHT22 readings
ref = db.reference("DHT22")

# Generate and push 5 readings
for _ in range(5):
    timestamp = datetime.utcnow().isoformat()
    data = {
        "sensor_name": "DHT22",
        "timestamp": timestamp,
        "temperature": round(random.uniform(20, 30), 2),
        "humidity": round(random.uniform(40, 60), 2)
    }
    ref.push(data)
    print("Inserted:", data)
    time.sleep(1)

# Query all data
all_data = ref.get()
print("All data in DHT22 node:", all_data)
