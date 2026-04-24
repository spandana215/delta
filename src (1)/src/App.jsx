import React from "react";
import UploadCard from "./components/UploadCard";
import "./styles/global.css";

function App() {
  return (
    <div className="min-h-screen gradient-bg flex items-center justify-center p-4">
      <div className="w-full max-w-4xl">
        <UploadCard />
      </div>
    </div>
  );
}

export default App;