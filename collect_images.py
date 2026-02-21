import cv2
import os

DATA_DIR = "../dataset/raw"

label = input("Enter label: ")

path = os.path.join(DATA_DIR, label)

os.makedirs(path, exist_ok=True)

cap = cv2.VideoCapture(0)

count = 0

while True:

    ret, frame = cap.read()

    cv2.imshow("Collect Images", frame)

    key = cv2.waitKey(1)

    if key == ord('s'):

        filename = os.path.join(path, f"{count}.jpg")

        cv2.imwrite(filename, frame)

        print("Saved:", filename)

        count += 1

    elif key == 27:

        break

cap.release()

cv2.destroyAllWindows()