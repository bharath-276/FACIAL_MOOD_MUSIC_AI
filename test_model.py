from tensorflow.keras.models import load_model

model = load_model("model/emotion_model.h5")
model.summary()
print("✅ Model loaded perfectly")