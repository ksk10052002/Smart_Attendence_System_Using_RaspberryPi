import cv2
import numpy as np
import csv
import os
from datetime import datetime

recognizer = cv2.face.LBPHFaceRecognizer_create()

recognizer.read('trainer/trainer.yml')

labels = np.load(
    'trainer/labels.npy',
    allow_pickle=True
).item()

faceCascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

cam = cv2.VideoCapture(0)
cam.set(3, 640)
cam.set(4, 480)

font = cv2.FONT_HERSHEY_SIMPLEX

def markAttendance(name, sid):

    today = datetime.now().strftime("%d-%m-%Y")

    already_marked = False

    if os.path.exists("Attendance.csv"):

        with open("Attendance.csv", "r") as f:

            lines = f.readlines()

            for line in lines:

                entry = line.strip().split(",")

                if len(entry) >= 4:

                    if entry[1] == sid and entry[3] == today:
                        already_marked = True
                        break

    if not already_marked:

        with open("Attendance.csv", "a", newline='') as f:

            writer = csv.writer(f)

            now = datetime.now()

            time = now.strftime("%H:%M:%S")
            date = now.strftime("%d-%m-%Y")

            writer.writerow([name, sid, time, date])

            print(f"{name} Attendance Marked")

# def markAttendance(name, sid):

#     already_marked = False

#     if os.path.exists("Attendance.csv"):

#         with open("Attendance.csv", "r") as f:

#             lines = f.readlines()

#             for line in lines:
#                 if sid in line:
#                     already_marked = True
#                     break

#     if not already_marked:

#         with open("Attendance.csv", "a", newline='') as f:

#             writer = csv.writer(f)

#             now = datetime.now()

#             time = now.strftime("%H:%M:%S")
#             date = now.strftime("%d-%m-%Y")

#             writer.writerow([name, sid, time, date])

while True:

    ret, img = cam.read()

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = faceCascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5
    )

    for (x,y,w,h) in faces:

        cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2)

        id, confidence = recognizer.predict(
            gray[y:y+h, x:x+w]
        )

        if confidence < 55:

            student = labels[id]

            name, sid = student.split("_")

            markAttendance(name, sid)

            confidence_text = f"{round(100 - confidence)}%"

            cv2.putText(
                img,
                f"{name}-{sid}",
                (x+5,y-5),
                font,
                1,
                (255,255,255),
                2
            )

            cv2.putText(
                img,
                confidence_text,
                (x+5,y+h-5),
                font,
                1,
                (255,255,0),
                1
            )

        else:

            cv2.putText(
                img,
                "Unknown",
                (x+5,y-5),
                font,
                1,
                (0,0,255),
                2
            )

    cv2.imshow('Attendance System', img)

    k = cv2.waitKey(10) & 0xff

    if k == 27:
        break

cam.release()
cv2.destroyAllWindows()