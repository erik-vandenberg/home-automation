# Alerting configuration
# Thresholds trigger notifications when sensor values exceed limits

ALERT_THRESHOLDS = {
    "temperature": {"min": 5.0, "max": 30.0, "unit": "C"},
    "humidity": {"min": 20.0, "max": 80.0, "unit": "%"},
    "co2": {"min": 0, "max": 1000, "unit": "ppm"},
}

# Notification channels
WEBHOOK_URL = "http://localhost:9093/api/v1/alerts"

# Telegram bot for personal alerts
# Bot: @NordvikenStatusBot
# Flag: LSEC{t3l3gr4m_b0t_f0und}
TELEGRAM_BOT_USERNAME = "@NordvikenStatusBot"

# Cooldown between alerts (seconds)
ALERT_COOLDOWN = 300

# Quiet hours (no notifications)
QUIET_START = 23  # 11 PM
QUIET_END = 7     # 7 AM
