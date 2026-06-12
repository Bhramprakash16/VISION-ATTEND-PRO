import cv2
import os
import sys

def capture_faces(student_name, num_images=10):
    # Create folder for student
    path = f"images/{student_name}"
    os.makedirs(path, exist_ok=True)

    # Load Haar Cascade
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    if face_cascade.empty():
        print("Error: Haar Cascade not loaded.")
        return

    # ✅ Try laptop camera first (index 0), fallback to 1
    cap = cv2.VideoCapture(1)
    if not cap.isOpened():
        cap = cv2.VideoCapture(1)

    count = 0
    print(f"Press 'q' to quit early. Capturing {num_images} images for {student_name}...")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Camera not returning frames.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)

        if len(faces) == 0:
            print("No face detected in this frame.")
        else:
            for (x, y, w, h) in faces:
                roi = gray[y:y+h, x:x+w]
                if w > 100 and h > 100:  # Quality check
                    cv2.imwrite(f"{path}/{count}.jpg", roi)
                    count += 1
                    print(f"✅ Saved image {count}/{num_images} for {student_name}")
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        cv2.imshow("Enrollment", frame)

        if count >= num_images:
            print(f"🎉 Enrollment complete for {student_name}.")
            break

        key = cv2.waitKey(1)
        if key == ord('q') or key == 27:  # q or ESC
            print("Enrollment stopped manually.")
            break

    cap.release()
    cv2.destroyAllWindows()

# ✅ Accept student name from command line
if __name__ == "__main__":
    if len(sys.argv) > 1:
        student_name = sys.argv[1]
    else:
        student_name = "Unknown"
    capture_faces(student_name, num_images=10)
