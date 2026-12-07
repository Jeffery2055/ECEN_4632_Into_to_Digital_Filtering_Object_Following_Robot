
import serial
import time

arduino = serial.Serial('COM11', 115200, timeout=2)

# Allow Arduino to reset after opening serial
time.sleep(2)

# Clear any startup messages
arduino.reset_input_buffer()

commands = ['L', 'R', 'F', 'S']

for command in commands:

    print("Sending:", command)

    arduino.write(command.encode())
    arduino.flush()

    # Wait for Arduino acknowledgment
    while True:

        response = arduino.readline().decode().strip()

        if response:
            print(response)

        if response == "DONE":
            break

arduino.close()
print("Test complete")
