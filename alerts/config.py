import os

ALERT_THRESHOLDS = {
    "temperature": {"min": 5.0, "max": 30.0, "unit": "C"},
    "humidity": {"min": 20.0, "max": 80.0, "unit": "%"},
    "co2": {"min": 0, "max": 1000, "unit": "ppm"},
}

WEBHOOK_URL = os.getenv("ALERT_WEBHOOK_URL", "http://localhost:9093/api/v1/alerts")
TELEGRAM_BOT_USERNAME = os.getenv("TELEGRAM_BOT", "")

ALERT_COOLDOWN = int(os.getenv("ALERT_COOLDOWN", "300"))
QUIET_START = 23
QUIET_END = 7
