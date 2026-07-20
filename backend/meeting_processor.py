"""
meeting_processor.py

Handles:
- Saving uploaded meeting files
- Extracting text from TXT, PDF and DOCX
- Cleaning transcript text
- Metadata generation
"""

import os
import re
import shutil
import logging
from pathlib import Path
from typing import Dict

import fitz  # PyMuPDF
from docx import Document
from fastapi import UploadFile

# --------------------------------------------------
# Logging
# --------------------------------------------------

logger = logging.getLogger(__name__)

# --------------------------------------------------
# Constants
# --------------------------------------------------

UPLOAD_DIR = Path("uploads")

SUPPORTED_EXTENSIONS = {
    ".txt",
    ".pdf",
    ".docx"
}

UPLOAD_DIR.mkdir(exist_ok=True)

# --------------------------------------------------
# Exceptions
# --------------------------------------------------

class UnsupportedFileError(Exception):
    """Raised when uploaded file type is not supported."""


class EmptyTranscriptError(Exception):
    """Raised when transcript contains no readable text."""


# --------------------------------------------------
# Save Uploaded File
# --------------------------------------------------

async def save_upload_file(file: UploadFile) -> Path:
    """
    Save uploaded meeting transcript.

    Returns
    -------
    Path
        Saved file path.
    """

    extension = Path(file.filename).suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise UnsupportedFileError(
            f"Unsupported file type: {extension}"
        )

    destination = UPLOAD_DIR / file.filename

    with destination.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    logger.info("Uploaded file saved at %s", destination)

    return destination


# --------------------------------------------------
# TXT Reader
# --------------------------------------------------

def read_txt(path: Path) -> str:
    """Read plain text transcript."""

    with path.open(
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


# --------------------------------------------------
# PDF Reader
# --------------------------------------------------

def read_pdf(path: Path) -> str:
    """Extract text from PDF."""

    document = fitz.open(path)

    pages = []

    for page in document:
        pages.append(page.get_text())

    document.close()

    return "\n".join(pages)


# --------------------------------------------------
# DOCX Reader
# --------------------------------------------------

def read_docx(path: Path) -> str:
    """Extract text from Word document."""

    document = Document(path)

    paragraphs = [
        p.text
        for p in document.paragraphs
        if p.text.strip()
    ]

    return "\n".join(paragraphs)


# --------------------------------------------------
# Clean Text
# --------------------------------------------------

def clean_text(text: str) -> str:
    """
    Clean transcript.
    """

    text = text.replace("\t", " ")

    text = re.sub(r"\s+", " ", text)

    text = text.strip()

    return text


# --------------------------------------------------
# Transcript Extraction
# --------------------------------------------------

def extract_meeting_text(file_path: Path) -> str:
    """
    Detect file type and extract transcript.
    """

    extension = file_path.suffix.lower()

    if extension == ".txt":
        text = read_txt(file_path)

    elif extension == ".pdf":
        text = read_pdf(file_path)

    elif extension == ".docx":
        text = read_docx(file_path)

    else:
        raise UnsupportedFileError(
            f"{extension} is not supported."
        )

    text = clean_text(text)

    if not text:
        raise EmptyTranscriptError(
            "Transcript is empty."
        )

    logger.info(
        "Transcript extracted successfully."
    )

    return text


# --------------------------------------------------
# Metadata
# --------------------------------------------------

def transcript_metadata(
    file_path: Path,
    text: str
) -> Dict:
    """
    Generate transcript metadata.
    """

    words = len(text.split())

    characters = len(text)

    return {

        "file_name": file_path.name,

        "file_size_kb": round(
            os.path.getsize(file_path) / 1024,
            2
        ),

        "word_count": words,

        "character_count": characters,

        "extension": file_path.suffix

    }


# --------------------------------------------------
# Full Processing
# --------------------------------------------------

async def process_meeting_file(
    upload_file: UploadFile
) -> Dict:
    """
    Complete pipeline.

    Save file
    ↓
    Extract text
    ↓
    Clean transcript
    ↓
    Generate metadata
    """

    saved_path = await save_upload_file(upload_file)

    transcript = extract_meeting_text(saved_path)

    metadata = transcript_metadata(
        saved_path,
        transcript
    )

    return {

        "path": str(saved_path),

        "transcript": transcript,

        "metadata": metadata

    }