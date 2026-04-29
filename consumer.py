import json
from kafka import KafkaConsumer
import streamlit as st
import pandas as pd
import time

KAFKA_TOPIC = 'sensor-data'
KAFKA_SERVER = 'localhost:9092'

consumer = KafkaConsumer(
    KAFKA_TOPIC,
    bootstrap_servers=KAFKA_SERVER,
    auto_offset_reset='latest',
    value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)

st.set_page_config(page_title="IoT Sensor Dashboard", layout="wide")
st.title("🔊 HC-SR04 Live Distance Monitor")
st.markdown("**Real-time sensor data via Kafka**")

col1, col2, col3 = st.columns(3)
metric_box = col1.empty()
status_box = col2.empty()
chart_placeholder = st.empty()

data = []

for message in consumer:
    reading = message.value
    distance = reading['distance_cm']
    timestamp = reading['timestamp']

    data.append({"Time": timestamp, "Distance (cm)": distance})
    df = pd.DataFrame(data[-50:])  # Keep last 50 readings

    # Update metric
    metric_box.metric("📏 Current Distance", f"{distance} cm")

    # Status
    if distance < 10:
        status_box.error("🚨 OBJECT VERY CLOSE!")
    elif distance < 30:
        status_box.warning("⚠️ Object Nearby")
    else:
        status_box.success("✅ Clear")

    # Live chart
    chart_placeholder.line_chart(df.set_index("Time")["Distance (cm)"])