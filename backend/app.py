from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from backend.ai_engine import analyze_leaf_image
from backend.database import (
    init_db,
    save_detection,
    get_all_detections,
    delete_all_detections
)
import logging

# Initialize app
app = FastAPI(
    title="Smart Plant Disease AI API",
    version="2.0.0"
)

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ✅ Initialize database on startup
@app.on_event("startup")
def startup_event():
    init_db()
    logger.info("✅ Database initialized successfully")


# ✅ Root endpoint
@app.get("/")
def root():
    return {
        "message": "🌿 Smart Plant Disease AI API Running",
        "version": "2.0.0"
    }


# ✅ Disease Detection Endpoint
@app.post("/detect")
async def detect_disease(file: UploadFile = File(...)):
    try:
        contents = await file.read()

        # Call AI engine
        result = analyze_leaf_image(contents)

        # Save to database
        save_detection(
            result.get("disease_name"),
            result.get("disease_type"),
            result.get("severity"),
            result.get("confidence")
        )

        return JSONResponse(content=result)

    except Exception as e:
        logger.error(f"Error during detection: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


# ✅ History Endpoint
@app.get("/history")
def get_history():
    try:
        rows = get_all_detections()

        history = []
        for row in rows:
            history.append({
                "id": row[0],
                "disease_name": row[1],
                "disease_type": row[2],
                "severity": row[3],
                "confidence": row[4],
                "timestamp": row[5]
            })

        return {"history": history}

    except Exception as e:
        logger.error(f"Error fetching history: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")


# ✅ Delete All History Endpoint
@app.delete("/delete-history")
def clear_history():
    try:
        delete_all_detections()
        return {"message": "All detection history deleted successfully"}
    except Exception as e:
        logger.error(f"Error deleting history: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")