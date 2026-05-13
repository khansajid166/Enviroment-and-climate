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
    humidity = round(random.uniform(40, 80), 2)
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

    if temp < -50 or temp > 60:
     print("Invalid temperature detected!")
   
    time.sleep(5)