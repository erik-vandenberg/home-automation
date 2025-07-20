#include <WiFi.h>
#include <PubSubClient.h>
#include <Adafruit_BME280.h>
#include <BH1750.h>

// Outdoor weather station: BME280 (temp/hum/pressure) + BH1750 (light)
// Powered by 18650 + solar panel, deep sleep between readings

#define SLEEP_MINUTES 5
#define BATTERY_PIN 34

Adafruit_BME280 bme;
BH1750 lightMeter;
WiFiClient espClient;
PubSubClient client(espClient);

float readBatteryVoltage() {
  int raw = analogRead(BATTERY_PIN);
  return (raw / 4095.0) * 3.3 * 2;  // voltage divider
}

void publishWeather() {
  float temp = bme.readTemperature();
  float hum = bme.readHumidity();
  float pressure = bme.readPressure() / 100.0F;
  float lux = lightMeter.readLightLevel();
  float battery = readBatteryVoltage();

  char payload[256];
  snprintf(payload, sizeof(payload),
    "{\"location\":\"outdoor\",\"temp\":%.1f,\"hum\":%.1f,\"pressure\":%.1f,\"lux\":%.0f,\"battery\":%.2f}",
    temp, hum, pressure, lux, battery);

  client.publish("home/sensors/weather", payload);
}

void setup() {
  Serial.begin(115200);
  Wire.begin();
  bme.begin(0x76);
  lightMeter.begin();

  WiFi.begin("IoT-Network");
  while (WiFi.status() != WL_CONNECTED) delay(500);

  client.setServer("192.168.1.100", 1883);
  client.connect("esp32-weather");
  publishWeather();
  client.disconnect();

  esp_sleep_enable_timer_wakeup(SLEEP_MINUTES * 60 * 1000000ULL);
  esp_deep_sleep_start();
}

void loop() {} // never reached — deep sleep
