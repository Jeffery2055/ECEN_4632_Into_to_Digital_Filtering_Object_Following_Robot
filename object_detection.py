
import cv2
import requests
import numpy as np

stream_url = "http://192.168.4.1:81/stream"

response = requests.get(
    stream_url,
    stream=True,
    timeout=(5, 30)
)

bytes_data = b""

while True:

    for chunk in response.iter_content(chunk_size=1024):

        if not chunk:
            continue

        bytes_data += chunk

        start = bytes_data.find(b'\xff\xd8')
        end = bytes_data.find(b'\xff\xd9')

        if start != -1 and end != -1 and end > start:

            jpg = bytes_data[start:end + 2]
            bytes_data = bytes_data[end + 2:]

            frame = cv2.imdecode(
                np.frombuffer(jpg, dtype=np.uint8),
                cv2.IMREAD_COLOR
            )

            if frame is None:
                continue

            # Convert image to HSV
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

            # Red color ranges
            lower_red1 = np.array([0, 100, 80])
            upper_red1 = np.array([10, 255, 255])

            lower_red2 = np.array([170, 100, 80])
            upper_red2 = np.array([180, 255, 255])

            # Create masks
            mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
            mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

            mask = cv2.bitwise_or(mask1, mask2)

            # Remove small noise
            kernel = np.ones((5, 5), np.uint8)
            mask = cv2.morphologyEx(
                mask, cv2.MORPH_OPEN, kernel
            )
            mask = cv2.morphologyEx(
                mask, cv2.MORPH_CLOSE, kernel
            )

            # Find contours
            contours, _ = cv2.findContours(
                mask,
                cv2.RETR_EXTERNAL,
                cv2.CHAIN_APPROX_SIMPLE
            )

            # Find largest red object
            if contours:

                largest = max(contours, key=cv2.contourArea)
                area = cv2.contourArea(largest)

                if area > 300:

                    x, y, w, h = cv2.boundingRect(largest)

                    center_x = x + w // 2
                    center_y = y + h // 2

                    camera_center = frame.shape[1] // 2
                    error_x = center_x - camera_center

                    # Draw bounding box and center
                    cv2.rectangle(
                        frame, (x, y), (x+w, y+h),
                        (0, 255, 0), 2
                    )

                    cv2.circle(
                        frame, (center_x, center_y),
                        5, (255, 0, 0), -1
                    )

                    cv2.putText(
                        frame,
                        f"Error X: {error_x}",
                        (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7, (0, 255, 0), 2
                    )

            cv2.imshow("Red Ball Tracking", frame)
            cv2.imshow("Red Detection Mask", mask)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                response.close()
                cv2.destroyAllWindows()
                raise SystemExit
