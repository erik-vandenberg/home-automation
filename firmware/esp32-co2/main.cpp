#include <WiFi.h>
#include <PubSubClient.h>
#include <MHZ19.h>
#include <SoftwareSerial.h>

MHZ19 co2sensor;
SoftwareSerial co2Serial(16, 17);

void setup() {
  co2Serial.begin(9600);
  co2sensor.begin(co2Serial);
  co2sensor.autoCalibration(false);
}

void loop() {
  int co2 = co2sensor.getCO2();
  // publish to MQTT...
  delay(30000);
}
