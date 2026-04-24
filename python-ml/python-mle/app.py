import google.generativeai as genai


from fastapi import FastAPI, File, UploadFile
import numpy as np
from PIL import Image
import tensorflow as tf
import io
import json

app = FastAPI()

genai.configure(api_key="AIzaSyAQYZwlb5odgTKJwsC-9mY1kp6Vo3415C4")
#genai.configure(api_key="AIzaSyB6MoHiVZ2V0btYeee9fmvV6HWr659JNfw")

class_names = {
    0: "Speed limit 20 km/h",
    1: "Speed limit 30 km/h",
    2: "Speed limit 50 km/h",
    3: "Speed limit 60 km/h",
    4: "Speed limit 70 km/h",
    5: "Speed limit 80 km/h",
    6: "End of speed limit 80 km/h",
    7: "Speed limit 100 km/h",
    8: "Speed limit 120 km/h",
    9: "No passing",
    10: "No passing for vehicles over 3.5 tons",
    11: "Right-of-way at the next intersection",
    12: "Priority road",
    13: "Yield",
    14: "Stop",
    15: "No vehicles",
    16: "Vehicles over 3.5 tons prohibited",
    17: "No entry",
    18: "General caution",
    19: "Dangerous curve to the left",
    20: "Dangerous curve to the right",
    21: "Double curve",
    22: "Bumpy road",
    23: "Slippery road",
    24: "Road narrows on the right",
    25: "Road work",
    26: "Traffic signals",
    27: "Pedestrians",
    28: "Children crossing",
    29: "Bicycles crossing",
    30: "Beware of ice/snow",
    31: "Wild animals crossing",
    32: "End of all speed and passing limits",
    33: "Turn right ahead",
    34: "Turn left ahead",
    35: "Ahead only",
    36: "Go straight or right",
    37: "Go straight or left",
    38: "Keep right",
    39: "Keep left",
    40: "Roundabout mandatory",
    41: "End of no passing",
    42: "End of no passing for vehicles over 3.5 tons"
}

# Load model
model = tf.keras.models.load_model("traffic_sign_model.keras")

# Class labels (adjust if needed)
classes = [str(i) for i in range(43)]

from fastapi import UploadFile, File
import cv2
import tempfile
import os



model1 = genai.GenerativeModel("gemini-2.5-flash-lite")


def preprocess_image(image_bytes):
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    image = image.resize((96, 96))
    image = np.array(image) / 255.0
    image = np.expand_dims(image, axis=0)
    return image

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        image_bytes = await file.read()
        image_pil = Image.open(io.BytesIO(image_bytes))
        image = preprocess_image(image_bytes)

        prediction = model.predict(image)
        class_id = int(np.argmax(prediction))
        confidence = float(np.max(prediction))

        label = class_names.get(class_id, "Unknown")


        answer = """ know the traffic sign and give json output strictly in JSON Format
        {
            "label": "",
            "action_to_be_taken": ""
            "prediction_confidence": ""
            "importance":""
        }
        """

        resp = model1.generate_content([answer, image_pil])
        print(resp.text)
        clean_text = resp.text.strip()
        clean_text = clean_text.replace("```json", "").replace("```", "").strip()
        result = json.loads(clean_text)



        def generate_adas_alert(label, confidence):
            prompt = f""" You are an ADAS System. Generate a short, clear driving alert for:
            Traffic Sign: {label}
            Confidence: {confidence:.2f}

            Rules:
            - Keep it under 15 words
            - Be direct and safety-focused
            - No extra explanation
            """

            response = model1.generate_content(prompt)
            return response.text.strip()
        
        alert = generate_adas_alert(label, confidence)

        
        def get_severity(label):
            critical = ["Stop", "No entry", "No vehicles"]
            warning = ["Pedestrians", "Children crossing", "Slippery road"]

            if label in critical:
                return "HIGH"
            elif label in warning: 
                return "MEDIUM"
            else: 
                return "LOW"
            
            
        
        return {
            "results": [result]
        }
        
    except Exception as e:
        return {
           
            "error": str(e)}
    
@app.post("/process-video")
async def process_video(file: UploadFile = File(...)):
    try:
        temp = tempfile.NamedTemporaryFile(delete=False)
        temp.write(await file.read())
        temp.close()

        print("Video saved:", temp.name)

        cap = cv2.VideoCapture(temp.name)

        ret, frame = cap.read()

        if not ret:
            return {"error": "Could not read video"}

        # Convert frame
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_image = Image.fromarray(frame_rgb)

        print("Frame extracted")

        answer = """ look for only traffic sign present label it with the name of that traffic sign
        Return ONLY valid JSON. No markdown.

        {
          "label": "",
          "action_to_be_taken": "",
          "prediction_confidence": "",
          "importance": ""
        }
        """

        resp = model1.generate_content([answer, pil_image])

        print("Gemini raw:", resp.text)

        clean_text = resp.text.strip()
        clean_text = clean_text.replace("```json", "").replace("```", "").strip()

        result = json.loads(clean_text)

        cap.release()
        os.unlink(temp.name)

        return {
            "results": result}

    except Exception as e:
        print("ERROR:", str(e))
        return {"error": str(e)}