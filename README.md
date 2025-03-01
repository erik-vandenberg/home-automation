# home-automation
Home sensor mesh using ESP32 + MQTT.

## Architecture
```
[ESP32 nodes] --MQTT--> [Mosquitto] --> [Collector] --> [InfluxDB]
                                                           |
                                                       [Grafana]
                                    [Alerter] --> [Telegram / Webhook]
```

## Sensors
| Type | Chip | Location |
|------|------|----------|
| Temp/Humidity | DHT22 | Living room, Bedroom, Kitchen |
| CO2 | MH-Z19B | Office |
| Motion | HC-SR501 | Hallway, Garage |

## Quick Start
```bash
cp .env.example .env
# fill in notification credentials
docker compose up -d
```
