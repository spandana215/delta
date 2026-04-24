import React, { useRef, useState } from "react";
import Webcam from "react-webcam";
import axios from "axios";

function WebcamCapture({ setResult }) {
  const webcamRef = useRef(null);
  const [loading, setLoading] = useState(false);

  const capture = async () => {
    const imageSrc = webcamRef.current.getScreenshot();

    // Convert base64 → blob
    const blob = await fetch(imageSrc).then(res => res.blob());

    const formData = new FormData();
    formData.append("file", blob, "capture.jpg");

    setLoading(true);

    try {
      const res = await axios.post(
        "http://localhost:5000/api/predict",
        formData
      );
      setResult(res.data);
    } catch (err) {
      console.error(err);
    }

    setLoading(false);
  };

  return (
    <div className="text-center">
      <Webcam
        ref={webcamRef}
        screenshotFormat="image/jpeg"
        className="rounded-xl shadow-md"
      />

      <button onClick={capture} className="btn-primary mt-3">
        {loading ? "Processing..." : "Capture & Predict"}
      </button>
    </div>
  );
}

export default WebcamCapture;