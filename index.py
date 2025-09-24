import cv2
import requests
import numpy as np

url = "http://70.172.34.49:8192/out.jpg?q=30&id=0.841679461660457&ampr=1736626017704"

while True:
    response = requests.get(url)
    if response.status_code == 200:
        img_array = np.array(bytearray(response.content), dtype=np.uint8)
        frame = cv2.imdecode(img_array, -1)
        if frame is not None:
            cv2.imshow('Camera Feed', frame)
        else:
            print("Failed to decode frame.")
    else:
        print("Failed to retrieve image. Status code:", response.status_code)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()