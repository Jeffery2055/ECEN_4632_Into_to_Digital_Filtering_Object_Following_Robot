
void setup() {
  Serial.begin(115200);
  Serial.setTimeout(100);

  Serial.println("Robot controller ready");
}

void loop() {

  if (Serial.available() > 0) {

    char command = Serial.read();

    // Ignore newline and carriage return
    if (command == '\n' || command == '\r') {
      return;
    }

    Serial.print("Received command: [");
    Serial.print(command);
    Serial.println("]");

    switch (command) {

      case 'L':
        Serial.println("Turning left");
        break;

      case 'R':
        Serial.println("Turning right");
        break;

      case 'F':
        Serial.println("Moving forward");
        break;

      case 'S':
        Serial.println("Stopping");
        break;

      default:
        Serial.println("Unknown command");
        break;
    }

    Serial.println("DONE");
  }
}
