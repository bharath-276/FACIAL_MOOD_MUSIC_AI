import cv2
import numpy as np
from tensorflow.keras.models import load_model

# Load trained model
model = load_model("model/emotion_model.h5")

emotion_labels = ['Angry', 'Disgust', 'Fear', 'Happy', 'Sad', 'Surprise', 'Neutral']

def predict_emotion(face_img):
    face_img = cv2.resize(face_img, (48, 48))
    face_img = cv2.cvtColor(face_img, cv2.COLOR_BGR2GRAY)
    face_img = face_img / 255.0
    face_img = np.reshape(face_img, (1, 48, 48, 1))

    prediction = model.predict(face_img)
    emotion = emotion_labels[np.argmax(prediction)]

    return emotion
