import firebase_admin
from firebase_admin import credentials, db
import random, time
from datetime import datetime

# Firebase setup
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred, {
    "databaseURL": "https://task-5-1-p-aedfd-default-rtdb.firebaseio.com/"
})

# Reference for SR04 readings
ref = db.reference("SR04")

# Generate and push 5 readings
for _ in range(5):
    timestamp = datetime.utcnow().isoformat()
    data = {
        "sensor_name": "SR04",
        "timestamp": timestamp,
        "distance_cm": round(random.uniform(5, 300), 2)
    }
    ref.push(data)
    print("Inserted:", data)
    time.sleep(1)

# Query all data
all_data = ref.get()
print("All data in SR04 node:", all_data)
