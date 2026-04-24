// backend-node/server.js

const express = require("express");
const cors = require("cors");

const predictRoute = require("./routes/predict");

const app = express();


app.use(cors());
app.use(express.json());

app.use("/api", predictRoute);



app.listen(5000, () => {
  console.log("Node server running on port 5000");
});


// const express = require("express");
// const router = express.Router();
// const multer = require("multer");
// const axios = require("axios");
// const FormData = require("form-data");

// const upload = multer();

// // POST /api/predict
// router.post("/predict", upload.single("file"), async (req, res) => {
//   try {
//     // Prepare form data for FastAPI
//     const formData = new FormData();
//     formData.append("file", req.file.buffer, req.file.originalname);

//     // Send to FastAPI
//     const response = await axios.post(
//       "http://127.0.0.1:8000/predict",
//       formData,
//       {
//         headers: formData.getHeaders(),
//       }
//     );

//     // Return response to frontend
//     res.json(response.data);

//   } catch (error) {
//     console.error("Error:", error.message);

//     res.status(500).json({
//       error: "Prediction failed",
//     });
//   }
// });

// module.exports = router;