import cv2
import os
import numpy as np
import pickle

def train_model():
    faces = []
    labels = []
    label_map = {}
    current_id = 0

    # Loop through each student folder
    for student in os.listdir("images"):
        student_path = os.path.join("images", student)
        if not os.path.isdir(student_path):
            continue

        # Assign numeric ID to each student
        if student not in label_map:
            label_map[student] = current_id
            current_id += 1

        for img_file in os.listdir(student_path):
            img_path = os.path.join(student_path, img_file)
            img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue
            faces.append(img)
            labels.append(label_map[student])

    # Train LBPH recognizer
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(labels))

    # Save trained model and labels
    recognizer.save("trainer.yml")
    with open("labels.pkl", "wb") as f:
        pickle.dump(label_map, f)

    print("✅ Training complete. Model saved as trainer.yml and labels.pkl")

# Example run
train_model()
