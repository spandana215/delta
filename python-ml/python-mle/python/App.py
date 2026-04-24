

# -------- IMPORTS --------
from fastapi import FastAPI, UploadFile, File
import numpy as np
import tensorflow as tf
import cv2
import tempfile
import os
from PIL import Image
import io
import json

app = FastAPI()

# -------- LOAD MODEL --------
model = tf.keras.models.load_model("traffic_sign_model.keras")

IMG_SIZE = (96, 96)

# -------- CLASS LABELS --------
class_names = [
    "Speed limit 20 km/h", "Speed limit 30 km/h", "Speed limit 50 km/h",
    "Speed limit 60 km/h", "Speed limit 70 km/h", "Speed limit 80 km/h",
    "End of speed limit 80 km/h", "Speed limit 100 km/h", "Speed limit 120 km/h",
    "No passing", "No passing for vehicles over 3.5 tons",
    "Right-of-way at the next intersection", "Priority road", "Yield",
    "Stop", "No vehicles", "Vehicles over 3.5 tons prohibited",
    "No entry", "General caution", "Dangerous curve to the left",
    "Dangerous curve to the right", "Double curve", "Bumpy road",
    "Slippery road", "Road narrows on the right", "Road work",
    "Traffic signals", "Pedestrians", "Children crossing",
    "Bicycles crossing", "Beware of ice/snow", "Wild animals crossing",
    "End of all speed and passing limits", "Turn right ahead",
    "Turn left ahead", "Ahead only", "Go straight or right",
    "Go straight or left", "Keep right", "Keep left",
    "Roundabout mandatory", "End of no passing",
    "End of no passing for vehicles over 3.5 tons"
]

# -------- YOLO-LIKE DETECTION (SIMULATION) --------
def detect_sign_region(image):
    """
    Simulated YOLO detection stage
    (In real system, YOLO returns bounding box)
    """
    h, w, _ = image.shape

    x1, y1 = int(w * 0.25), int(h * 0.25)
    x2, y2 = int(w * 0.75), int(h * 0.75)

    cropped = image[y1:y2, x1:x2]

    return cropped


# -------- PREPROCESS --------
def preprocess_image(image):
    image = cv2.resize(image, IMG_SIZE)
    image = image / 255.0
    image = np.expand_dims(image, axis=0)
    return image


# -------- RISK LEVEL --------
def get_risk_level(label):
    high = ["Stop", "No entry", "No vehicles"]
    medium = ["Pedestrians", "Children crossing", "Slippery road"]

    if label in high:
        return "High"
    elif label in medium:
        return "Medium"
    else:
        return "Low"


# -------- MAIN PREDICTION FUNCTION --------
def run_pipeline(image_np):
    # Step 1: Detection (YOLO)
    detected = detect_sign_region(image_np)

    # Step 2: Preprocess
    processed = preprocess_image(detected)

    # Step 3: Classification (MobileNetV2)
    prediction = model.predict(processed)

    class_id = int(np.argmax(prediction))
    confidence = float(np.max(prediction))

    label = class_names[class_id]

    return {
        "label": label,
        "action_to_be_taken": f"Follow instruction: {label}",
        "prediction_confidence": round(confidence, 2),
        "importance": get_risk_level(label)
    }


# =========================
# 📸 IMAGE / WEBCAM API
# =========================
@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        image_bytes = await file.read()

        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        image_np = np.array(image)

        result = run_pipeline(image_np)

        return {
            "results": [result]   # ALWAYS LIST
        }

    except Exception as e:
        return {"error": str(e)}


# =========================
# 🎥 VIDEO API
# =========================
@app.post("/process-video")
async def process_video(file: UploadFile = File(...)):
    try:
        temp = tempfile.NamedTemporaryFile(delete=False)
        temp.write(await file.read())
        temp.close()

        cap = cv2.VideoCapture(temp.name)

        results = []
        frame_count = 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            # Process every 30th frame
            if frame_count % 30 == 0:
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

                result = run_pipeline(frame_rgb)
                results.append(result)

            frame_count += 1

        cap.release()
        os.unlink(temp.name)

        # Safety fallback
        if not results:
            results = [{
                "label": "No sign detected",
                "action_to_be_taken": "Stay alert",
                "prediction_confidence": 0.0,
                "importance": "Low"
            }]

        return {
            "results": results[:10]   # limit for UI
        }

    except Exception as e:
        return {"error": str(e)}


# =========================
# ROOT CHECK
# =========================
@app.get("/")
def home():
    return {"message": "Traffic Sign Detection ML Service Running"}