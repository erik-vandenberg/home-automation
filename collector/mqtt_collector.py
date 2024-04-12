import json
import paho.mqtt.client as mqtt
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

MQTT_BROKER = "localhost"
INFLUX_URL = "http://localhost:8086"
INFLUX_TOKEN = "my-influx-token"
INFLUX_ORG = "home"
INFLUX_BUCKET = "sensors"

influx = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
write_api = influx.write_api(write_options=SYNCHRONOUS)

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    point = Point("environment") \
        .tag("room", data.get("room", "unknown")) \
        .tag("sensor_id", data.get("id", "unknown")) \
        .field("temperature", float(data.get("temp", 0))) \
        .field("humidity", float(data.get("hum", 0)))
    write_api.write(bucket=INFLUX_BUCKET, record=point)

client = mqtt.Client()
client.on_message = on_message
client.username_pw_set("collector", "mqtt_pass_123")
client.connect(MQTT_BROKER, 1883)
client.subscribe("home/sensors/#")
client.loop_forever()
