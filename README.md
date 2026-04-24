# 🚦 Traffic Sign Recognition and Driver Compliance through ADAS Systems

##  Overview

This project focuses on developing an intelligent **Advanced Driver Assistance System (ADAS)** that detects and classifies traffic signs using machine learning and computer vision techniques.

The system processes inputs from **images, webcam, and video streams** to identify traffic signs and provide driver compliance recommendations, improving road safety and decision-making.

---

## 🎯 Problem Statement

Drivers often miss or misinterpret traffic signs, leading to accidents and violations.
This project aims to:

* Automatically detect traffic signs
* Classify them accurately
* Provide actionable recommendations for driver compliance

---

## 🛠️ Tech Stack

* **Frontend:** (HTML, CSS, JavaScript / UI Framework)
* **Backend:** API-based server (Flask / Node.js)
* **Machine Learning:** Computer Vision + Deep Learning
* **Libraries:** OpenCV, NumPy, TensorFlow / PyTorch
* **Tools:** Git, GitHub

---

## ⚙️ System Architecture

The system follows a **multi-layered architecture**:

1. **Input Layer**

   * Image Upload
   * Webcam Stream
   * Video File Input

2. **Backend Layer**

   * Handles API requests
   * Routes data to ML pipeline

3. **ML Interface Layer**

   * Frame extraction (for video)
   * Image preprocessing
   * Data transformation

4. **Machine Learning Pipeline**

   * Detection Model → Finds traffic sign regions
   * Classification Model → Identifies sign category

5. **Output Layer**

   * Displays prediction results
   * Provides driver recommendations

---

## 🔄 Workflow

1. Input is provided (image/webcam/video)
2. Backend processes and routes data
3. Frames extracted (for video input)
4. Images are preprocessed:

   * Resizing
   * RGB conversion
   * Normalization
5. Detection model identifies traffic sign regions
6. Classification model predicts sign label
7. Results are aggregated and displayed

---

## Methodology

### 1. Input Acquisition

* **Image Input:** Direct upload
* **Webcam Input:** Real-time frame capture
* **Video Input:** Frame sampling for efficiency

### 2. Preprocessing

* Resize images to fixed dimensions
* Convert to RGB format
* Normalize pixel values
* Convert to tensors/arrays

### 3. Detection Stage

* Identifies regions of interest
* Generates bounding boxes
* Filters background noise

### 4. Classification Stage

* Classifies detected traffic signs
* Outputs:

  * Label
  * Confidence score

---

## 📊 Output

For each detected traffic sign:

* ✅ Traffic Sign Label
* 📈 Confidence Score
* ⚠️ Importance Level
* 🚗 Recommended Action

### 🎥 Video Processing

* Multiple frames analyzed
* Results aggregated
* Duplicate detections filtered

---

## 📂 Project Structure

```
traffic-sign-recognition/
│── frontend/
│── backend/
│── ml_model/
│── dataset/
│── app.py / server.js
│── README.md
```

---

## ⚡ Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/spandana215/traffic-sign-recognition.git
```

2. Navigate to project folder:

```bash
cd traffic-sign-recognition
```

3. Run the application:

```bash
python app.py
```

---


##  Future Enhancements

* Improve model accuracy
* Integrate real-time vehicle systems
* Add more traffic sign classes
* Deploy as a mobile/web application

---

## 🎯 Key Features

* Supports **Image, Video, and Webcam input**
* Real-time traffic sign detection
* Efficient frame sampling for videos
* Modular and scalable architecture
* Driver compliance recommendations

---



## 👩‍💻 Author

* **Spandana VR**
* GitHub: https://github.com/your-username

---

## ⭐ Support

If you found this project useful, please give it a ⭐ on GitHub!
