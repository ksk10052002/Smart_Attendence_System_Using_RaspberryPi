import cv2
import os

name = input("Enter Student Name: ")
sid = input("Enter Student ID: ")

folder = f"dataset/{name}_{sid}"

os.makedirs(folder, exist_ok=True)

cap = cv2.VideoCapture(0)

count = 0

while True:

    ret, frame = cap.read()

    cv2.imshow("Capture Images", frame)

    key = cv2.waitKey(1)

    # Press S to save image
    if key == ord('s'):

        img_name = f"{folder}/{count}.jpg"

        cv2.imwrite(img_name, frame)

        print(f"Saved {img_name}")

        count += 1

    # Press Q to quit
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()