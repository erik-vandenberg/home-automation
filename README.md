# home-automation
Home sensor mesh using ESP32 + MQTT.

## Architecture
- ESP32 nodes → MQTT broker → InfluxDB → Grafana
- Alerts via webhook

## Sensors
- Temperature (DHT22)
- Humidity (DHT22)
- CO2 (MH-Z19B)
- Motion (HC-SR501)
