import cv2
import tkinter as tk
from PIL import Image, ImageTk

from predictor import Predictor
from sentence_builder import SentenceBuilder
from speech import speak

class App:

    def __init__(self):

        self.window = tk.Tk()

        self.window.title("Sign Language Translator")

        self.cap = cv2.VideoCapture(0)

        self.predictor = Predictor()

        self.builder = SentenceBuilder()

        self.video_label = tk.Label(self.window)

        self.video_label.pack()

        self.text_label = tk.Label(self.window, font=("Arial", 20))

        self.text_label.pack()

        speak_button = tk.Button(

            self.window,

            text="Speak Sentence",

            command=self.speak_sentence

        )

        speak_button.pack()

        self.update()

        self.window.mainloop()

    def update(self):

        ret, frame = self.cap.read()

        if ret:

            letter = self.predictor.predict(frame)

            word, sentence = self.builder.add_letter(letter)

            display = f"Letter: {letter} | Word: {word} | Sentence: {sentence}"

            self.text_label.config(text=display)

            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            img = Image.fromarray(frame)

            imgtk = ImageTk.PhotoImage(image=img)

            self.video_label.imgtk = imgtk

            self.video_label.configure(image=imgtk)

        self.window.after(10, self.update)

    def speak_sentence(self):

        speak(self.builder.sentence)