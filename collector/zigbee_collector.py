import json
import paho.mqtt.client as mqtt
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

MQTT_BROKER = "localhost"
ZIGBEE_TOPIC = "zigbee2mqtt/#"

influx = InfluxDBClient(url="http://localhost:8086", token="my-influx-token", org="home")
write_api = influx.write_api(write_options=SYNCHRONOUS)

def on_message(client, userdata, msg):
    if msg.topic.startswith("zigbee2mqtt/bridge"):
        return  # skip bridge messages
    try:
        data = json.loads(msg.payload.decode())
        device = msg.topic.split("/")[-1]
        point = Point("zigbee") \
            .tag("device", device)
        if "temperature" in data:
            point = point.field("temperature", float(data["temperature"]))
        if "humidity" in data:
            point = point.field("humidity", float(data["humidity"]))
        if "contact" in data:
            point = point.field("contact", data["contact"])
        if "occupancy" in data:
            point = point.field("occupancy", data["occupancy"])
        write_api.write(bucket="sensors", record=point)
    except Exception as e:
        print(f"Error processing zigbee message: {e}")

client = mqtt.Client()
client.username_pw_set("collector", "mqtt_pass_123")
client.on_message = on_message
client.connect(MQTT_BROKER, 1883)
client.subscribe(ZIGBEE_TOPIC)
client.loop_forever()
