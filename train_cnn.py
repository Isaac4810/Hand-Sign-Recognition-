import numpy as np
import tensorflow as tf
import os

X = np.load("../dataset/processed/X.npy")

y = np.load("../dataset/processed/y.npy")

model = tf.keras.Sequential([

    tf.keras.layers.Conv2D(32, (3,3), activation='relu', input_shape=(64,64,3)),
    tf.keras.layers.MaxPooling2D(2,2),

    tf.keras.layers.Conv2D(64, (3,3), activation='relu'),
    tf.keras.layers.MaxPooling2D(2,2),

    tf.keras.layers.Conv2D(128, (3,3), activation='relu'),
    tf.keras.layers.MaxPooling2D(2,2),

    tf.keras.layers.Flatten(),

    tf.keras.layers.Dense(128, activation='relu'),

    tf.keras.layers.Dense(len(set(y)), activation='softmax')

])

model.compile(

    optimizer='adam',

    loss='sparse_categorical_crossentropy',

    metrics=['accuracy']

)

model.fit(

    X,

    y,

    epochs=10,

    validation_split=0.2

)

os.makedirs("../model", exist_ok=True)

model.save("../model/cnn_model.h5")

print("Model saved")