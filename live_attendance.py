import cv2
import pickle
import csv
from datetime import datetime
import os

def live_attendance():
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read("trainer.yml")

    with open("labels.pkl", "rb") as f:
        labels = pickle.load(f)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    cap = cv2.VideoCapture(1)
    if not cap.isOpened():
        cap = cv2.VideoCapture(1)

    marked = set()  # Track who has already been logged

    # ✅ Create a new file for today
    today = datetime.now().strftime("%Y-%m-%d")
    filename = f"attendance_{today}.csv"

    if not os.path.exists(filename):
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Name", "Time", "Date"])

    print("Press 'q' or ESC to quit attendance session.")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Camera not returning frames.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)

        for (x, y, w, h) in faces:
            roi = gray[y:y+h, x:x+w]
            id_, conf = recognizer.predict(roi)

            if conf < 50:
                name = [k for k, v in labels.items() if v == id_][0]

                if name not in marked:  # ✅ Only log once per session
                    now = datetime.now()
                    time_str = now.strftime("%H:%M:%S")
                    date_str = now.strftime("%Y-%m-%d")

                    with open(filename, "a", newline="") as f:
                        writer = csv.writer(f)
                        writer.writerow([name, time_str, date_str])

                    print(f"✅ {name} marked present at {time_str} on {date_str}")
                    marked.add(name)

                cv2.putText(frame, name, (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            else:
                cv2.putText(frame, "Unknown", (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        cv2.imshow("Attendance", frame)

        key = cv2.waitKey(1)
        if key == ord('q') or key == 27:
            print("Attendance session ended.")
            break

    cap.release()
    cv2.destroyAllWindows()

live_attendance()
