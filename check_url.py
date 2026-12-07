
import requests

urls = [
    "http://192.168.4.1/Test",
    "http://192.168.4.1:81/stream"
]

for url in urls:
    print("\nTesting:", url)

    try:
        response = requests.get(
            url,
            stream=True,
            timeout=(5, 5)
        )

        print("Status:", response.status_code)
        print("Content-Type:", response.headers.get("Content-Type"))
        print("Server:", response.headers.get("Server"))

        # Read a small amount of the response
        data = response.raw.read(64)
        print("First bytes:", data[:20])

        response.close()

    except requests.exceptions.RequestException as error:
        print("Connection failed:", error)
