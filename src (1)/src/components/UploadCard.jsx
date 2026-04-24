import React, { useState } from "react";
import axios from "axios";
import ResultCard from "./ResultCard";
import WebcamCapture from "./WebcamCapture";
import VideoUpload from "./VideoUpload";

function UploadCard() {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [mode, setMode] = useState("upload");

  // 📸 IMAGE UPLOAD
  const handleChange = (e) => {
    const f = e.target.files[0];
    setFile(f);
    setPreview(URL.createObjectURL(f));
    setResult(null);
  };

  const handleUpload = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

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
    <div className="glass-card p-12 max-w-6xl mx-auto text-center fade-in min-h-[500px]">

      {/* 🔥 Title */}
      <h1 className="text-6xl font-bold text-white mb-2">
        Traffic Sign Prediction
      </h1>
      <p className="text-gray-300 mb-6">
        {                                                     

                                               }
      </p>

      {/* 🔘 MODE SWITCH */}
      <div className="flex justify-center gap-3 mb-6">
        <button
          onClick={() => setMode("upload")}
          className={`px-4 py-2 rounded-lg transition ${
            mode === "upload"
              ? "bg-primary-600 text-white"
              : "bg-gray-700 text-gray-200"
          }`}
        >
          Image
        </button>

        <button
          onClick={() => setMode("webcam")}
          className={`px-4 py-2 rounded-lg transition ${
            mode === "webcam"
              ? "bg-primary-600 text-white"
              : "bg-gray-700 text-gray-200"
          }`}
        >
          Webcam
        </button>

        <button
          onClick={() => setMode("video")}
          className={`px-4 py-2 rounded-lg transition ${
            mode === "video"
              ? "bg-primary-600 text-white"
              : "bg-gray-700 text-gray-200"
          }`}
        >
          Video
        </button>
      </div>

      {/* 🔄 CONTENT BASED ON MODE */}

      {/* 📸 IMAGE */}
      {mode === "upload" && (
        <div className="space-y-4">
          <input type="file" onChange={handleChange} className="input" />

          {preview && (
            <img
              src={preview}
              alt="preview"
              className="mx-auto rounded-xl shadow-lg w-64 hover:scale-105 transition"
            />
          )}

          <button onClick={handleUpload} className="btn-primary w-full">
            {loading ? "Analyzing..." : "Analyze Image"}
          </button>
        </div>
      )}

      {/* 🎥 WEBCAM */}
      {mode === "webcam" && (
        <WebcamCapture setResult={setResult} />
      )}

      {/* 🎬 VIDEO */}
      {mode === "video" && (
        <VideoUpload setResult={setResult} />
      )}

      {/* 📊 RESULT */}


      {result && (
  result.results ? (
    <div className="mt-6 space-y-4 max-h-[350px] overflow-y-auto pr-2">
      {result.results.map((r, index) => (
        <ResultCard key={index} result={r} />
      ))}
    </div>
  ) : (
    <ResultCard result={result} />
  )
)}

    </div>
  );
}

export default UploadCard;