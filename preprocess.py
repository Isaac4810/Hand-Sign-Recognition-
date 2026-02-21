import os
import cv2
import numpy as np
import pickle

DATA_DIR = "../dataset/raw"
SAVE_DIR = "../dataset/processed"
MODEL_DIR = "../model"

IMG_SIZE = 64

X = []
y = []

labels = {}

label_id = 0

for label in os.listdir(DATA_DIR):

    labels[label_id] = label

    path = os.path.join(DATA_DIR, label)

    for img_name in os.listdir(path):

        img_path = os.path.join(path, img_name)

        img = cv2.imread(img_path)

        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

        X.append(img)

        y.append(label_id)

    label_id += 1

X = np.array(X) / 255.0

y = np.array(y)

os.makedirs(SAVE_DIR, exist_ok=True)

np.save(os.path.join(SAVE_DIR, "X.npy"), X)

np.save(os.path.join(SAVE_DIR, "y.npy"), y)

os.makedirs(MODEL_DIR, exist_ok=True)

with open(os.path.join(MODEL_DIR, "labels.pkl"), "wb") as f:

    pickle.dump(labels, f)

print("Preprocessing complete")