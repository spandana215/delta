# Core
import numpy as np
import os
import cv2
import matplotlib.pyplot as plt

# TensorFlow / Keras
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# Pretrained Model
from tensorflow.keras.applications import MobileNetV2

# Utilities
from PIL import Image

# Dataset directory
data_dir = "/content/traffic_sign_dataset"  # change path

IMG_SIZE = (96, 96)
BATCH_SIZE = 32

datagen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2,
    rotation_range=10,
    zoom_range=0.1,
    width_shift_range=0.1,
    height_shift_range=0.1
)

train_generator = datagen.flow_from_directory(
    data_dir,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training"
)

val_generator = datagen.flow_from_directory(
    data_dir,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation"
)

NUM_CLASSES = train_generator.num_classes

base_model = MobileNetV2(
    input_shape=(96, 96, 3),
    include_top=False,
    weights="imagenet"
)

# Freeze early layers
for layer in base_model.layers[:-30]:
    layer.trainable = False

model = models.Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dense(128, activation='relu'),
    layers.Dropout(0.5),
    layers.Dense(NUM_CLASSES, activation='softmax')
])

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.0001),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

history = model.fit(
    train_generator,
    validation_data=val_generator,
    epochs=5
)

class_names = list(train_generator.class_indices.keys())

def detect_sign_region(image):
    """
    Simulated YOLO detection stage
    In real implementation, YOLO returns bounding box
    """
    h, w, _ = image.shape
    
    # For demonstration: center crop
    x1, y1 = int(w*0.25), int(h*0.25)
    x2, y2 = int(w*0.75), int(h*0.75)
    
    cropped = image[y1:y2, x1:x2]
    
    return cropped
def preprocess_image(image):
    image = cv2.resize(image, IMG_SIZE)
    image = image / 255.0
    image = np.expand_dims(image, axis=0)
    return image

def predict_image(image_path):
    image = cv2.imread(image_path)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Step 1: Detection (YOLO)
    detected_region = detect_sign_region(image)

    # Step 2: Preprocess
    processed = preprocess_image(detected_region)

    # Step 3: Classification (MobileNetV2)
    prediction = model.predict(processed)

    class_id = np.argmax(prediction)
    confidence = float(np.max(prediction))

    label = class_names[class_id]

    return {
        "label": label,
        "confidence": confidence
    }

def process_video(video_path):
    cap = cv2.VideoCapture(video_path)

    results = []
    frame_count = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Sample frames
        if frame_count % 30 == 0:
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            detected = detect_sign_region(frame_rgb)
            processed = preprocess_image(detected)

            prediction = model.predict(processed)

            class_id = np.argmax(prediction)
            confidence = float(np.max(prediction))

            results.append({
                "label": class_names[class_id],
                "confidence": confidence
            })

        frame_count += 1

    cap.release()

    return results


model.save("traffic_sign_model.keras")
