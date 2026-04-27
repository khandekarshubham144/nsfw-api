from fastapi import FastAPI, UploadFile, File
from model import predict_nsfw
from database import save_log
from PIL import Image
import io

app = FastAPI(
   
)

@app.post("/nsfw-detect")
async def detect_nsfw(file: UploadFile = File(...)):
    try:
        
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))


        confidence = predict_nsfw(image)


        nsfw_detected = True if confidence >= 60 else False

        result_text = "NSFW" if nsfw_detected else "Safe"

        
        save_log(result_text, confidence)

        return {
            "success": True,
            "message": "Detection completed",
            "data": {
                "nsfw_detected": nsfw_detected,
                "confidence": round(confidence, 2)
            }
        }

    except Exception as e:
        return {
            "success": False,
            "message": str(e),
            "data": None
        }