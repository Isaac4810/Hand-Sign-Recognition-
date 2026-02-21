import tensorflow as tf
import numpy as np
import pickle
import cv2

class Predictor:

    def __init__(self):

        self.model = tf.keras.models.load_model("../model/cnn_model.h5")

        with open("../model/labels.pkl", "rb") as f:

            self.labels = pickle.load(f)

        self.img_size = 64

    def predict(self, frame):

        img = cv2.resize(frame, (self.img_size, self.img_size))

        img = img / 255.0

        img = np.reshape(img, (1, self.img_size, self.img_size, 3))

        prediction = self.model.predict(img, verbose=0)

        class_id = np.argmax(prediction)

        return self.labels[class_id]