import streamlit as st
import cv2
import numpy as np
from tensorflow.keras.models import load_model

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Mood Based Study Music",
    page_icon="🎧",
    layout="centered"
)

# ---------------- LOAD MODEL ----------------
@st.cache_resource
def load_emotion_model():
    return load_model("model/emotion_model.h5")

model = load_emotion_model()

# ---------------- LOAD FACE CASCADE ----------------
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# ---------------- EMOTIONS ----------------
emotion_labels = ["Angry", "Disgust", "Fear", "Happy", "Sad", "Surprise", "Neutral"]
music_links = {
    "Happy": "https://www.youtube.com/results?search_query=happy+study+music",
    "Sad": "https://www.youtube.com/results?search_query=relaxing+acoustic+study+music",
    "Angry": "https://www.youtube.com/results?search_query=calm+study+music",
    "Neutral": "https://www.youtube.com/results?search_query=deep+focus+music",
    "Fear": "https://www.youtube.com/results?search_query=peaceful+piano+study+music",
    "Surprise": "https://www.youtube.com/results?search_query=ambient+study+music",
    "Disgust": "https://www.youtube.com/results?search_query=soft+instrumental+music"
}


music_map = {
    "Angry": "Lo-fi calm beats 🎧",
    "Disgust": "Soft instrumental 🎼",
    "Fear": "Peaceful piano 🎹",
    "Happy": "Upbeat focus music 🎶",
    "Sad": "Relaxing acoustic 🎸",
    "Surprise": "Ambient study music 🎧",
    "Neutral": "Deep focus music 🎼"
}

# ---------------- UI ----------------
st.title("🎧 Mood Based Study Music Recommender")
st.caption("AI detects your mood and suggests study music")

start = st.button("▶ Start Camera")
stop = st.button("⏹ Stop Camera")

frame_window = st.empty()
emotion_text = st.empty()
music_text = st.empty()

# ---------------- CAMERA LOGIC ----------------
if start:
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        st.error("❌ Cannot access camera")
    else:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                st.warning("⚠️ Camera stopped")
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(
                gray, scaleFactor=1.3, minNeighbors=5
            )

            for (x, y, w, h) in faces:
                roi_gray = gray[y:y+h, x:x+w]
                roi_gray = cv2.resize(roi_gray, (48, 48))
                roi_gray = roi_gray / 255.0
                roi_gray = np.reshape(roi_gray, (1, 48, 48, 1))

                prediction = model.predict(roi_gray, verbose=0)
                confidence = np.max(prediction) * 100

                emotion = emotion_labels[np.argmax(prediction)]
                music = music_map[emotion]

                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                cv2.putText(
                    frame,
                    emotion,
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9,
                    (0, 255, 0),
                    2
                )

                emotion_text.markdown(
                    f"### 😊 Detected Mood: **{emotion}**  \n"
                    f"📊 Confidence: **{confidence:.2f}%**"
                )

                music_text.markdown(
                    f"### 🎶 Recommended Music: **{music_map[emotion]}**  \n"
                    f"🔗 [Open Music]({music_links[emotion]})"
                )


            frame_window.image(frame, channels="BGR")

            if stop:
                break

        cap.release()
        cv2.destroyAllWindows()

else:
    st.info("📸 Click **Start Camera** to begin mood detection")
