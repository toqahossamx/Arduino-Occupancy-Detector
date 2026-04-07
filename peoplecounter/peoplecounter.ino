#include <SoftwareSerial.h>
#include <NewPing.h>

#define TRIG_IN A1
#define TRIG_OUT 3
#define   ECHO_IN A2
#define ECHO_OUT 4

#define MAX_DISTANCE   20 
#define DEFAULT_DISTANCE   45 
#define MIN_DISTANCE   15 

SoftwareSerial mySerial(10, 11); // RX, TX (pins 10 and 11)

float distance_in, distance_out;
int count = 0; 
bool   prev_inblocked = false, prev_outblocked = false; 

  NewPing   sonar[2] = 
  {  
  NewPing(TRIG_IN, ECHO_IN, MAX_DISTANCE),   
  NewPing(TRIG_OUT,   ECHO_OUT, MAX_DISTANCE)
  };

void   setup() 
{
  Serial.begin(9600);
  mySerial.begin(9600);
  pinMode(2, OUTPUT); pinMode(5, OUTPUT); pinMode(A0, OUTPUT);   pinMode(A3, OUTPUT); pinMode(11, OUTPUT);
  digitalWrite(2, HIGH); digitalWrite(5,   LOW); digitalWrite(A0, HIGH); digitalWrite(A3, LOW); digitalWrite(11, LOW);
  Serial.println("Type\tCount\tDistance(cm)");
}

void loop() 
{
  distance_in = sonar[0].ping_cm();
   delay(40); 
  distance_out = sonar[1].ping_cm();
  delay(40);
  if (distance_in < MAX_DISTANCE && distance_in > 0) 
  { 
   if (prev_inblocked   == false) 
   {
     count++; 
     Serial.print("ENTER,"); 
     Serial.print(count); 
     Serial.print(","); 
     Serial.println(distance_in);
     mySerial.print("ENTER,"); 
     mySerial.print(count); 
     mySerial.print(","); 
     mySerial.println(distance_in);
   }
    prev_inblocked = true;
  } 
  else 
  {
    prev_inblocked = false;
  }
  if (distance_out < MAX_DISTANCE   && distance_out > 0) 
  {
    if (prev_outblocked == false) 
    {
      count--;  
      Serial.print("ENTER,"); 
      Serial.print(count); 
      Serial.print(","); 
      Serial.println(distance_in);
      mySerial.print("EXIT,"); 
      mySerial.print(count); 
      mySerial.print(","); 
      mySerial.println(distance_out);
    }
    prev_outblocked = true;
  } 
  else 
  {
    prev_outblocked = false;
  }
}
