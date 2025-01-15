#include <WiFi.h>
#include <PubSubClient.h>
#define PIR_PIN 27

bool lastState = false;

void loop() {
  bool motion = digitalRead(PIR_PIN);
  if (motion && !lastState) {
    client.publish("home/sensors/motion", "{\"room\":\"hallway\",\"motion\":true}");
  }
  lastState = motion;
  delay(100);
}
