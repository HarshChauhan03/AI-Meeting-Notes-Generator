"""
main.py

AI Meeting Notes Generator Backend

Framework:
- FastAPI

Features:
- Upload Meeting Transcript
- Generate AI Summary
- Chat with Meeting (RAG)

Author: Harsh Chauhan
"""

import logging
from pathlib import Path

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException
)

from fastapi.middleware.cors import CORSMiddleware

from meeting_processor import (
    process_meeting_file,
    UnsupportedFileError,
    EmptyTranscriptError
)

from summarizer import (
    generate_meeting_summary
)

from rag_engine import (
    build_vector_store,
    answer_question
)

from models import ChatRequest

from config import settings

# =====================================================
# Logging
# =====================================================

logging.basicConfig(

    level=logging.INFO,

    format="%(asctime)s | %(levelname)s | %(message)s"

)

logger = logging.getLogger(__name__)

# =====================================================
# FastAPI
# =====================================================

app = FastAPI(

    title="AI Meeting Notes Generator",

    description="""
AI powered Meeting Notes Generator

Features

- Upload transcript
- AI Summary
- Action Items
- Meeting Chat
- Semantic Search
""",

    version="1.0.0"

)

# =====================================================
# CORS
# =====================================================

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)

# =====================================================
# Global Variables
# =====================================================

CURRENT_TRANSCRIPT = ""

CURRENT_METADATA = {}

# =====================================================
# Root
# =====================================================

@app.get("/")

async def root():

    return {

        "message": "AI Meeting Notes Generator API",

        "version": "1.0.0",

        "status": "Running"

    }

# =====================================================
# Health Check
# =====================================================

@app.get("/health")

async def health():

    return {

        "status": "healthy",

        "gemini_model": settings.GEMINI_MODEL,

        "vector_store": str(Path("vector_store").exists())

    }

# =====================================================
# Upload Meeting Transcript
# =====================================================

@app.post("/upload")

async def upload_meeting(

    file: UploadFile = File(...)

):

    global CURRENT_TRANSCRIPT

    global CURRENT_METADATA

    try:

        result = await process_meeting_file(file)

        CURRENT_TRANSCRIPT = result["transcript"]

        CURRENT_METADATA = result["metadata"]

        build_vector_store(

            CURRENT_TRANSCRIPT

        )

        logger.info(

            "Meeting transcript uploaded successfully."

        )

        return {

            "message": "Meeting uploaded successfully.",

            "metadata": CURRENT_METADATA

        }

    except UnsupportedFileError as e:

        raise HTTPException(

            status_code=400,

            detail=str(e)

        )

    except EmptyTranscriptError as e:

        raise HTTPException(

            status_code=400,

            detail=str(e)

        )

    except Exception as e:

        logger.exception(e)

        raise HTTPException(

            status_code=500,

            detail="Failed to process meeting transcript."

        )
    
# =====================================================
# Generate Meeting Summary
# =====================================================

@app.post("/summary")
async def generate_summary():

    global CURRENT_TRANSCRIPT

    if not CURRENT_TRANSCRIPT:

        raise HTTPException(
            status_code=400,
            detail="Please upload a meeting transcript first."
        )

    try:

        summary = generate_meeting_summary(
            CURRENT_TRANSCRIPT
        )

        return summary

    except Exception as e:

        logger.exception(e)

        raise HTTPException(
            status_code=500,
            detail="Failed to generate meeting summary."
        )


# =====================================================
# Chat With Meeting
# =====================================================

@app.post("/chat")
async def chat_with_meeting(
    request: ChatRequest
):

    global CURRENT_TRANSCRIPT

    if not CURRENT_TRANSCRIPT:

        raise HTTPException(
            status_code=400,
            detail="Upload a meeting transcript first."
        )

    try:

        answer = answer_question(
            request.question
        )

        return {
            "question": request.question,
            "answer": answer
        }

    except Exception as e:

        logger.exception(e)

        raise HTTPException(
            status_code=500,
            detail="Failed to generate answer."
        )


# =====================================================
# Transcript Metadata
# =====================================================

@app.get("/metadata")
async def get_metadata():

    global CURRENT_METADATA

    if not CURRENT_METADATA:

        raise HTTPException(
            status_code=404,
            detail="No meeting uploaded."
        )

    return CURRENT_METADATA


# =====================================================
# Application Information
# =====================================================

@app.get("/info")
async def app_information():

    return {

        "application": "AI Meeting Notes Generator",

        "version": "1.0.0",

        "framework": "FastAPI",

        "llm": settings.GEMINI_MODEL,

        "embedding_model": "models/embedding-001",

        "vector_database": "FAISS",

        "status": "Running"

    }


# =====================================================
# Startup Event
# =====================================================

@app.on_event("startup")
async def startup_event():

    logger.info("=" * 60)
    logger.info("AI Meeting Notes Generator Started")
    logger.info("=" * 60)
    logger.info("Gemini Model : %s", settings.GEMINI_MODEL)
    logger.info("Server Ready")


# =====================================================
# Shutdown Event
# =====================================================

@app.on_event("shutdown")
async def shutdown_event():

    logger.info("=" * 60)
    logger.info("Server Stopped")
    logger.info("=" * 60)


# =====================================================
# Global Exception Handler
# =====================================================

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):

    logger.exception(exc)

    return {
        "success": False,
        "message": "Internal Server Error",
        "detail": str(exc)
    }


# =====================================================
# Run Server
# =====================================================

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )