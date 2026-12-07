// Final movement program for object following robot

// Motor pins
const int right_pwm = 5;
const int left_pwm = 6;
const int right_dir = 7;
const int left_dir = 8;
const int motor_standby = 3;

//Motor speed 0-255
const int motor_speed = 70;

//stop if communication is lost
const unsigned long command_timeout = 600;

unsigned long lastCommandTime = 0;

//stop both motors
void stopMotors()
{
  analogWrite(right_pwm, 0);
  analogWrite(left_pwm, 0);

  digitalWrite(motor_standby, LOW);
}

//Control both motors
void setMotors(bool rightDirection, int rightSpeed, bool leftDirection, int leftSpeed)
{
  digitalWrite(motor_standby, HIGH);

  digitalWrite(right_dir, rightDirection);
  digitalWrite(left_dir, leftDirection);

  analogWrite(right_pwm, rightSpeed);
  analogWrite(left_pwm, leftSpeed);
}

//Execute movement command
void executeCommand(char command)
{
  switch(command)
  {
    case 'F':
      //Both motors forward
      setMotors(true, motor_speed, true, motor_speed);
      break;
    
    case 'L':
      setMotors(true, motor_speed, false, motor_speed);
      break;
    
    case 'R':
      setMotors(false, motor_speed, true, motor_speed);
      break;

    case 'S':
      stopMotors();
      break;

    default:
      stopMotors();
      break;
  }
}

void setup() {
  // put your setup code here, to run once:
  Serial.begin(115200);

  pinMode(right_pwm, OUTPUT);
  pinMode(left_pwm, OUTPUT);
  pinMode(right_dir, OUTPUT);
  pinMode(left_dir, OUTPUT);
  pinMode(motor_standby, OUTPUT);

  stopMotors();

  lastCommandTime = millis();

  Serial.println("Motor Controller Ready");
}

void loop() {
  // put your main code here, to run repeatedly:
  while(Serial.available() > 0)
  {
    char command = Serial.read();

    //ignore line endings
    if(command == '\n' || command == '\r')
    {
      continue;
    }

    lastCommandTime = millis();

    executeCommand(command);
  }

  //Communication watchdog
  if(millis() - lastCommandTime > command_timeout)
  {
    stopMotors();
  }
}
