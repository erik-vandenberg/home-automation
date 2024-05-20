#include <WiFi.h>
#include <PubSubClient.h>
#include <DHT.h>
#include <ArduinoJson.h>

#define DHT_PIN 4
#define DHT_TYPE DHT22

const char* ssid = "IoT-Network";
const char* mqtt_server = "192.168.1.100";
const char* room = "living_room";

DHT dht(DHT_PIN, DHT_TYPE);
WiFiClient espClient;
PubSubClient client(espClient);

void publishSensorData() {
  float temp = dht.readTemperature();
  float hum = dht.readHumidity();
  if (isnan(temp) || isnan(hum)) return;

  StaticJsonDocument<128> doc;
  doc["room"] = room;
  doc["temp"] = temp;
  doc["hum"] = hum;
  doc["id"] = WiFi.macAddress();

  char payload[128];
  serializeJson(doc, payload);
  client.publish("home/sensors/env", payload);
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  WiFi.begin(ssid);
  while (WiFi.status() != WL_CONNECTED) delay(500);
  client.setServer(mqtt_server, 1883);
}

void loop() {
  if (!client.connected()) client.connect("esp32-dht22");
  client.loop();
  publishSensorData();
  delay(30000);
}
