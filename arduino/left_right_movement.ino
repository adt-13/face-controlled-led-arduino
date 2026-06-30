const int leftLedPin = 8;  
const int rightLedPin = 9; 

void setup() {
  pinMode(leftLedPin, OUTPUT);
  pinMode(rightLedPin, OUTPUT);

  Serial.begin(9600);

  digitalWrite(leftLedPin, HIGH);
  digitalWrite(rightLedPin, HIGH);
}

void loop() {
  if (Serial.available() > 0) {
    char command = Serial.read();

    if (command == 'L') { 
      digitalWrite(leftLedPin, LOW);   
      digitalWrite(rightLedPin, HIGH);  
    }
    else if (command == 'R') { 
      digitalWrite(leftLedPin, HIGH);  
      digitalWrite(rightLedPin, LOW); 
    }
    else if (command == 'C') { 
      digitalWrite(leftLedPin, HIGH);  
      digitalWrite(rightLedPin, HIGH);  
    }
  }
}