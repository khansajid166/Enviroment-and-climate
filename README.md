🌍 Environmental & Climate Technology Security Lab (FULL GUIDE)
🧠 1. Architecture Overview (Explain in Presentation)

Flow:

Sensor Data (simulated Python)
        ↓
Data Validation + Hashing (Integrity)
        ↓
InfluxDB (Secure Storage with Token Auth)
        ↓
Grafana (Secure Dashboard Visualization)
⚙️ 2. Prerequisites (Install First)
Install:
Docker Desktop
Python
Git

👉 Enable:

Virtualization (BIOS)
WSL (if Windows)
📦 3. Create Project Folder
mkdir climate-security-lab
cd climate-security-lab
🐳 4. Docker Compose Setup

Create file: docker-compose.yml

version: "3.8"

services:
  influxdb:
    image: influxdb:2.7
    container_name: influxdb
    ports:
      - "8086:8086"
    volumes:
      - influxdb_data:/var/lib/influxdb2
    environment:
      DOCKER_INFLUXDB_INIT_MODE: setup
      DOCKER_INFLUXDB_INIT_USERNAME: admin
      DOCKER_INFLUXDB_INIT_PASSWORD: strongpassword
      DOCKER_INFLUXDB_INIT_ORG: climate-org
      DOCKER_INFLUXDB_INIT_BUCKET: climate-bucket
      DOCKER_INFLUXDB_INIT_ADMIN_TOKEN: mysecrettoken

  grafana:
    image: grafana/grafana
    container_name: grafana
    ports:
      - "3000:3000"
    depends_on:
      - influxdb

volumes:
  influxdb_data:
▶️ Run Containers
docker-compose up -d
🔐 5. Access Services
InfluxDB → http://localhost:8086
Grafana → http://localhost:3000

Grafana login:

admin / admin
🧪 6. Python Sensor Simulation + Security

Install dependencies:

pip install influxdb-client
📄 Create sensor.py
import time
import random
import hashlib
from influxdb_client import InfluxDBClient, Point, WritePrecision

# Secure config
token = "mysecrettoken"
org = "climate-org"
bucket = "climate-bucket"
url = "http://localhost:8086"

client = InfluxDBClient(url=url, token=token, org=org)
write_api = client.write_api()

def generate_data():
    temperature = round(random.uniform(20, 40), 2)
    humidity = round(random.uniform(30, 80), 2)
    return temperature, humidity

def hash_data(temp, hum):
    data_string = f"{temp}-{hum}"
    return hashlib.sha256(data_string.encode()).hexdigest()

while True:
    temp, hum = generate_data()
    data_hash = hash_data(temp, hum)

    point = (
        Point("climate")
        .tag("location", "lab")
        .field("temperature", temp)
        .field("humidity", hum)
        .field("hash", data_hash)
    )

    write_api.write(bucket=bucket, org=org, record=point)

    print(f"Sent: Temp={temp}, Hum={hum}, Hash={data_hash}")

    time.sleep(5)
▶️ Run Simulation
python sensor.py
📊 7. Connect Grafana to InfluxDB
In Grafana:
Go to Settings → Data Sources
Add InfluxDB
Config:
URL: http://influxdb:8086
Organization: climate-org
Token: mysecrettoken
Bucket: climate-bucket
📈 8. Create Dashboard
Go to Create → Dashboard
Add Panel
Query:
from(bucket: "climate-bucket")
  |> range(start: -1h)
  |> filter(fn: (r) => r._measurement == "climate")

👉 Visualize:

Temperature graph
Humidity graph
