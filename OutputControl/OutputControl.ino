#include <SoftwareSerial.h>
#define LED_PIN 13


SoftwareSerial mySerial(10, 11); 
bool ledIsOn = false;  


void setup() {
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  Serial.begin(9600);
  mySerial.begin(9600);
  Serial.println("Light");
}


void loop() {
  if (mySerial.available()) {
    int count = mySerial.parseInt(); 
    if (count > 0 && !ledIsOn) {
      digitalWrite(LED_PIN, HIGH);
      ledIsOn = true;
      Serial.println("Light on\t");
    }
    else if (count == 0 && ledIsOn) {
      digitalWrite(LED_PIN, LOW);
      ledIsOn = false;
      Serial.println("Light off\t");
    }
  }
}
