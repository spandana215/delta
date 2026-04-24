import React, { useState } from "react";
import axios from "axios";

function VideoUpload({ setResult }) {
  const [video, setVideo] = useState(null);
  const [processing, setProcessing] = useState(false);

  const handleChange = (e) => {
    setVideo(e.target.files[0]);
  };

  const handleUpload = async () => {
    if (!video) return;

    const formData = new FormData();
    formData.append("file", video);

    setProcessing(true);

    try {
      const res = await axios.post(
        "http://localhost:5000/api/process-video",
        formData
      );

      setResult(res.data);
    } catch (err) {
      console.error(err);
    }

    setProcessing(false);
  };

  return (
    <div className="text-center space-y-4">
      <input type="file" accept="video/*" onChange={handleChange} />

      <button onClick={handleUpload} className="btn-primary">
        {processing ? "Processing Video..." : "Upload Video"}
      </button>
    </div>
  );
}

export default VideoUpload;