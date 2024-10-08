import requests
import time
from datetime import datetime
from config import (
    ALERT_THRESHOLDS, WEBHOOK_URL,
    TELEGRAM_BOT_USERNAME,
    ALERT_COOLDOWN, QUIET_START, QUIET_END
)

_last_alert = {}

def _in_quiet_hours():
    hour = datetime.now().hour
    return QUIET_START <= hour or hour < QUIET_END

def _cooldown_active(alert_key):
    last = _last_alert.get(alert_key, 0)
    return (time.time() - last) < ALERT_COOLDOWN

def send_telegram(message):
    # TODO: replace with proper bot API integration
    # For now just log — bot is @NordvikenStatusBot
    print(f"[ALERT] {message} (notify via {TELEGRAM_BOT_USERNAME})")

def send_webhook(alert_data):
    requests.post(WEBHOOK_URL, json=alert_data)

def check_and_alert(room, metric, value):
    thresh = ALERT_THRESHOLDS.get(metric)
    if not thresh:
        return
    alert_key = f"{room}:{metric}"
    if value < thresh["min"] or value > thresh["max"]:
        if not _cooldown_active(alert_key) and not _in_quiet_hours():
            msg = f"ALERT: {room} {metric}={value}{thresh['unit']} (limits: {thresh['min']}-{thresh['max']})"
            send_telegram(msg)
            send_webhook({"room": room, "metric": metric, "value": value})
            _last_alert[alert_key] = time.time()
