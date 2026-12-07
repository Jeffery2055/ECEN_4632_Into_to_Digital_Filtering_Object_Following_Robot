import cv2
import requests
import numpy as np

stream_url = "http://192.168.4.1:81/stream"

try:
    response = requests.get(
        stream_url,
        stream=True,
        timeout=(5, 30)
    )

    response.raise_for_status()

    print("Connected to camera!")

    bytes_data = b""

    for chunk in response.iter_content(chunk_size=1024):

        if not chunk:
            continue

        bytes_data += chunk

        # Find the beginning and end of a JPEG image
        start = bytes_data.find(b'\xff\xd8')
        end = bytes_data.find(b'\xff\xd9')

        if start != -1 and end != -1 and end > start:

            jpg = bytes_data[start:end + 2]

            bytes_data = bytes_data[end + 2:]

            frame = cv2.imdecode(
                np.frombuffer(jpg, dtype=np.uint8),
                cv2.IMREAD_COLOR
            )

            if frame is not None:
                cv2.imshow("ESP32 Camera", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    response.close()

except requests.exceptions.RequestException as error:
    print("Connection error:", error)

finally:
    cv2.destroyAllWindows()
