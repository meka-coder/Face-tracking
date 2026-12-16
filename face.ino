
#include <Servo.h>

Servo panServo;   // Controls horizontal movement (X axis)
Servo tiltServo;  // Controls vertical movement (Y axis)

// Connect servos to PWM pins
const int panPin = 9;
const int tiltPin = 10;

// Camera resolution (Standard OpenCV default is 640x480)
const int camWidth = 640;
const int camHeight = 480;

void setup() {
  Serial.begin(9600);
  
  panServo.attach(panPin);
  tiltServo.attach(tiltPin);

  // Initialize servos to center position
  panServo.write(90);
  tiltServo.write(90);
}

void loop() {
  if (Serial.available() > 0) {
    // Read the string sent from Python until the newline character (\n)
    String data = Serial.readStringUntil('\n');
    
    // Find the comma separating X and Y
    int commaIndex = data.indexOf(',');

    if (commaIndex > 0) {
      // Split the string into X and Y strings
      String xString = data.substring(0, commaIndex);
      String yString = data.substring(commaIndex + 1);

      // Convert the strings to integers
      int xPos = xString.toInt();
      int yPos = yString.toInt();

      // Ensure we aren't getting junk data
      if (xPos >= 0 && yPos >= 0) {
        
        // Map X and Y from camera resolution to servo angles (0 to 180)
        // If your servo moves the wrong direction, swap the 180 and 0 here.
        int panAngle = map(xPos, 0, camWidth, 180, 0); 
        int tiltAngle = map(yPos, 0, camHeight, 180, 0);

        // Move the servos
        panServo.write(panAngle);
        tiltServo.write(tiltAngle);
      }
    }
  }
}