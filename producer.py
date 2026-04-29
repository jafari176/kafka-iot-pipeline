import serial
import json
import time
from kafka import KafkaProducer

# ---- CONFIG ----
SERIAL_PORT = 'COM10'
BAUD_RATE = 9600
KAFKA_TOPIC = 'sensor-data'
KAFKA_SERVER = 'localhost:9092'
# ----------------

# Connect to Kafka
producer = KafkaProducer(
    bootstrap_servers=KAFKA_SERVER,
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Connect to Arduino Serial
ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
time.sleep(2)  # Wait for serial to stabilize

print("✅ Connected to Arduino on COM10")
print("✅ Kafka Producer ready")
print("📡 Streaming sensor data...\n")

while True:
    try:
        line = ser.readline().decode('utf-8').strip()

        if "Distance:" in line:
            # Parse: "Distance: 23.45 cm"
            distance = float(line.replace("Distance:", "").replace("cm", "").strip())

            # Filter out bad readings
            if distance > 400 or distance <= 0:
                print(f"⚠️  Out of range reading skipped: {distance} cm")
                continue

            # Build message
            message = {
                "distance_cm": distance,
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            }

            # Send to Kafka
            producer.send(KAFKA_TOPIC, value=message)
            print(f"📤 Sent to Kafka: {message}")

    except Exception as e:
        print(f"❌ Error: {e}")
        time.sleep(1)