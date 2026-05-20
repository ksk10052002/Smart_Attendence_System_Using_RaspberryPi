import cv2
import os

name = os.environ.get("student_name")
sid = os.environ.get("student_id")

folder = f"dataset/{name}_{sid}"

os.makedirs(folder, exist_ok=True)

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

cam = cv2.VideoCapture(0)

count = 0

while True:

    ret, img = cam.read()

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(gray, 1.3, 5)

    for (x,y,w,h) in faces:

        cv2.rectangle(img, (x,y), (x+w,y+h), (255,0,0), 2)

        count += 1

        face = gray[y:y+h, x:x+w]

        cv2.imwrite(
            f"{folder}/{count}.jpg",
            face
        )

        cv2.imshow('image', img)

    k = cv2.waitKey(100) & 0xff

    if k == 27:
        break

    elif count >= 50:
        break

print("Images Captured")

cam.release()
cv2.destroyAllWindows()