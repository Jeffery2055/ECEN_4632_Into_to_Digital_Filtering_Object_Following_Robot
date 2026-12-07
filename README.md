[README.md](https://github.com/user-attachments/files/36006158/README.md)
# ECEN_4632_Into_to_Digital_Filtering_Object_Following_Robot

A camera-based object-following robot built with the **ELEGOO Smart
Robot Car v4.0**, an **ESP32-WROVER Camera v1.5**, an **Arduino UNO
R3**, and Python-based computer vision. The current implementation
detects and follows a **red ball**.

**Author:** Jeremiah Gault

## Overview

The goal of this project is to make a mobile robot detect a specific
object, estimate its position in the camera frame, and move to follow
it. Unlike approaches based only on ultrasonic or infrared distance
sensors, camera-based detection can distinguish objects by visual
properties such as color and shape. This provides a path toward tracking
selected objects---and potentially people---without responding to every
object in front of the robot.

## Hardware

The robot is based on the ELEGOO Smart Robot Car v4.0 kit. The project
does not require every component included in the kit. The key hardware
is:

-   Arduino UNO R3
-   ESP32-WROVER Camera v1.5
-   ELEGOO SmartCar-Shield v1.1, or an equivalent motor driver/shield
-   Rechargeable 2000 mAh lithium battery
-   Four DC gear motors
-   Four wheels
-   Small, lightweight robot frame

The ELEGOO kit includes these components and an assembly guide.

## Software and System Architecture

The software is divided into two main parts:

1.  **Object detection (Python):** Runs on a computer, receives the
    ESP32 camera stream over Wi-Fi, and detects the red ball.
2.  **Robot control (Arduino):** Receives movement commands from Python
    over a wired serial connection and controls the motors through the
    motor shield.

### Object-detection workflow

1.  Power the ESP32-WROVER camera. When using the ELEGOO-provided camera
    firmware, the camera broadcasts its own Wi-Fi network.
2.  Connect the computer to the camera's Wi-Fi network.
3.  Run `check_url.py` to test the camera stream URLs provided for the
    ELEGOO camera.
4.  Once the stream is available, run `object_detection.py`.
5.  Check the camera view and HSV mask, then move a red ball in front of
    the camera to test detection.

The Python display shows the camera image with a detection overlay and a
separate HSV mask. The detection overlay includes a bounding box and an
approximated object center.

### Arduino communication and movement

1.  Connect the computer to the Arduino using a wired connection.
2.  If using the ELEGOO motor shield, set its switch to **UPLOAD**, not
    **CAM**. The CAM setting is intended for control through the ELEGOO
    app.
3.  Run `Talk_to_Arduino` and `Talk_to_Python` to check that serial
    communication is working.
4.  Run `object_tracking.py` to verify that Python sends movement
    commands when the red ball is detected.
5.  Upload `final_movement_program.ino` to the Arduino. The robot can
    then follow the red ball.

The report describes the Python and Arduino programs as separate parts
of the system. Refer to the source files in the repository for the exact
command format and implementation details.

## Project Images

![Elegoo Smart Robot Car v4.0 hardware used for the
project.](images/figure_1.png)

* Fig.1 Elegoo Smart Robot Car v4.0 hardware used for the project.*

![Python camera view with the red-object detection overlay and
corresponding HSV mask.](images/figure_2.png)

*Fig. 2 Python camera view with the red-object detection overlay and
corresponding HSV mask.*

![Example terminal output showing movement commands sent from
Python.](images/figure_3.png)

*Fig. 3 Example terminal output showing movement commands sent from Python.*

## Results

Testing showed that the robot could detect and follow a red ball around
a room, including when other objects obstructed parts of the camera
frame. The Python detection was able to locate the ball in different
areas of the image without being easily confused by other objects.
Communication between Python and the Arduino allowed the robot to
respond to changes in the ball's location and to the ball leaving the
camera frame.

## Limitations

The current implementation requires the Arduino to remain wired to the
computer so it can receive movement commands from Python. This limits
the robot's mobility and requires the computer to stay close to it.

## Conclusion
To finish the robot works as expected and is able to accurately follow and track a red ball around a room, the robot is able to quickly react to changes in the object’s location or its removal from the frame. The use of the Elegoo Smart Robot kit v4.0 was especially helpful as it shortened the time needed for this project by removing the need to design an entire chassis or build a whole robot from scratch while also designing object detections. One big limitation is the wired connection to the Arduino, fixing this would open up to mobility of the robot substantially. Should I continue working on this project the next goal would be to get the robot either communicating wirelessly with the Python code or to run all of the detections locally on the robot so that the computer can be removed entirely and the robot can operate anywhere.
