import cv2
import numpy as np
from PIL import Image
import os

path = 'dataset'

recognizer = cv2.face.LBPHFaceRecognizer_create()

detector = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml"
)

def getImagesAndLabels(path):

    imagePaths = []

    labels = []

    faces = []

    label_map = {}

    current_id = 0

    for folder in os.listdir(path):

        folder_path = os.path.join(path, folder)

        label_map[current_id] = folder

        for image_name in os.listdir(folder_path):

            imagePath = os.path.join(folder_path, image_name)

            PIL_img = Image.open(imagePath).convert('L')

            img_numpy = np.array(PIL_img, 'uint8')

            faces.append(img_numpy)

            labels.append(current_id)

        current_id += 1

    return faces, labels, label_map

faces, labels, label_map = getImagesAndLabels(path)

print("Training Faces...")

recognizer.train(faces, np.array(labels))

recognizer.save('trainer/trainer.yml')

np.save('trainer/labels.npy', label_map)

print("Model Trained Successfully")