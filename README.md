# 🔊 Real-Time IoT Sensor Pipeline with Apache Kafka

A real-time IoT data pipeline that streams live distance measurements from an **HC-SR04 ultrasonic sensor** through **Apache Kafka** to a **live Streamlit dashboard** — built with Python, Arduino, and Docker.

---

## 📸 Demo

> Live distance readings from HC-SR04 sensor flowing through Kafka into a real-time dashboard

![Dashboard](dashboard_screenshot.png)

---

## 🏗️ System Architecture

```
System-Diagram.png
[HC-SR04 Sensor]
      ↓  (echo/trig pulses)
[Arduino Uno - COM10]
      ↓  (Serial: "Distance: X cm")
[producer.py - Python]
      ↓  (JSON: {distance_cm, timestamp})
[Apache Kafka - Docker - Port 9092]
      ↓  (Topic: sensor-data)
[consumer.py - Python]
      ↓  (parsed data)
[Streamlit Dashboard - localhost:8501]
      ├── 📏 Live Distance Metric
      ├── 📈 Real-time Line Chart
      └── 🚨 Proximity Alert System
```

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| Hardware | Arduino Uno + HC-SR04 Ultrasonic Sensor |
| Firmware | Arduino C++ (Serial output) |
| Message Broker | Apache Kafka 7.4.0 (Confluent) |
| Coordinator | Apache Zookeeper 7.4.0 |
| Containerization | Docker + Docker Compose |
| Producer | Python + `kafka-python` + `pyserial` |
| Consumer | Python + `kafka-python` |
| Dashboard | Streamlit + Pandas |

---

## 📁 Project Structure

```
kafka_iot/
│
├── docker-compose.yml      # Kafka + Zookeeper setup
├── producer.py             # Reads Arduino serial → publishes to Kafka
├── consumer.py             # Reads from Kafka → Streamlit dashboard
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Docker Desktop installed and running
- Python 3.x
- Arduino IDE
- Arduino Uno + HC-SR04 ultrasonic sensor

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/kafka-iot-pipeline.git
cd kafka-iot-pipeline
```

### 2. Start Kafka with Docker

```bash
docker-compose up -d
```

Verify both containers are running:

```bash
docker ps
```

You should see:
```
system_design-kafka-1       Up
system_design-zookeeper-1   Up
```

### 3. Install Python dependencies

```bash
pip install kafka-python pyserial streamlit pandas
```

### 4. Upload Arduino firmware

Wire the HC-SR04 to Arduino:

| HC-SR04 Pin | Arduino Pin |
|---|---|
| VCC | 5V |
| GND | GND |
| Trig | Pin 9 |
| Echo | Pin 10 |

Upload `arduino/sensor.ino` via Arduino IDE. Open Serial Monitor to verify distance readings appear.

### 5. Run the Producer

Close Arduino Serial Monitor first, then:

```bash
python producer.py
```

You should see:
```
✅ Connected to Arduino on COM10
✅ Kafka Producer ready
📡 Streaming sensor data...

📤 Sent to Kafka: {'distance_cm': 23.45, 'timestamp': '2026-04-29 20:38:27'}
```

### 6. Run the Dashboard (in a new terminal)

```bash
streamlit run consumer.py
```

Open your browser at **http://localhost:8501**

---

## 📨 Kafka Message Format

Messages are published as JSON to the `sensor-data` topic:

```json
{
  "distance_cm": 23.45,
  "timestamp": "2026-04-29 20:38:27"
}
```

---

## 🚨 Alert Thresholds

| Distance | Status |
|---|---|
| < 10 cm | 🚨 OBJECT VERY CLOSE |
| 10 – 30 cm | ⚠️ Object Nearby |
| > 30 cm | ✅ Clear |

---

## 🧠 Key Kafka Concepts Demonstrated

- **Producer** — `producer.py` publishes sensor readings to Kafka topic
- **Consumer** — `consumer.py` subscribes and reads messages in real time
- **Topic** — `sensor-data` acts as the message channel
- **Decoupling** — producer and consumer run completely independently
- **Message Persistence** — Kafka stores messages even if consumer is temporarily offline
- **Real-time Streaming** — sub-second latency from sensor to dashboard

---

## 🛑 Stopping the Project

```bash
# Stop Kafka containers
docker-compose down

# Stop producer/consumer
Ctrl + C
```

---

## 👨‍💻 Author

**Syed Ali Hussnain**
Computer Engineering — UET Taxila (23-CP-27)

---

## 📄 License

MIT License — feel free to use and modify.
