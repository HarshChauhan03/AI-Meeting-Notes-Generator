# 📝 AI Meeting Notes Generator

An AI-powered Meeting Notes Generator built with **FastAPI**, **Streamlit**, **LangChain**, **Google Gemini**, and **FAISS**. This application automatically analyzes meeting transcripts, generates structured meeting notes, extracts action items, identifies decisions, and allows users to ask questions about the meeting using Retrieval-Augmented Generation (RAG).

---

## 🚀 Features

- Upload meeting transcripts (.txt, .pdf, .docx)
- AI-generated meeting summary
- Extract meeting participants
- Identify discussion points
- Extract action items
- Detect project risks
- Identify decisions made during the meeting
- Suggest next steps
- Extract important keywords
- Follow-up date detection
- Ask questions about the meeting using RAG
- Download generated meeting minutes

---

## 🏗️ Project Architecture

```
User
   │
   ▼
Streamlit Frontend
   │
   ▼
FastAPI Backend
   │
   ├──────────────► Meeting Processor
   │
   ├──────────────► Gemini AI
   │
   ├──────────────► LangChain
   │
   ├──────────────► FAISS Vector Database
   │
   ▼
Meeting Summary + Chat Response
```

---

# 📂 Project Structure

```
AI-Meeting-Notes-Generator/

│
├── backend/
│   ├── main.py
│   ├── config.py
│   ├── meeting_processor.py
│   ├── summarizer.py
│   ├── rag_engine.py
│   ├── prompts.py
│   ├── models.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── app.py
│   ├── api.py
│   ├── utils.py
│   └── styles.css
│
├── uploads/
│
├── vector_store/
│
├── sample_data/
│   └── meeting.txt
│
├── README.md
│
└── .gitignore
```

---

# ⚙️ Technologies Used

### Backend

- Python
- FastAPI
- Uvicorn
- LangChain
- Google Gemini
- FAISS
- Pydantic

### Frontend

- Streamlit

### AI

- Google Gemini 2.5 Flash
- LangChain
- Google Embeddings

### Vector Database

- FAISS

### Document Processing

- PyMuPDF
- python-docx

---

# 📥 Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/AI-Meeting-Notes-Generator.git

cd AI-Meeting-Notes-Generator
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r backend/requirements.txt
```

---

# 🔑 Configure Environment Variables

Create a `.env` file inside the **backend** folder.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
GEMINI_MODEL=gemini-2.5-flash
```

---

# ▶️ Run Backend

```bash
cd backend

uvicorn main:app --reload
```

Backend URL

```
http://127.0.0.1:8000
```

---

# ▶️ Run Frontend

Open a new terminal

```bash
cd frontend

streamlit run app.py
```

Frontend URL

```
http://localhost:8501
```

---

# 📄 API Endpoints

## Upload Meeting

```
POST /upload
```

Upload a meeting transcript.

---

## Generate Summary

```
POST /summary
```

Generate AI-powered meeting notes.

---

## Chat with Meeting

```
POST /chat
```

Ask questions about the uploaded meeting transcript.

Example

```json
{
    "question":"What action items were assigned?"
}
```

---

## Metadata

```
GET /metadata
```

Returns uploaded meeting metadata.

---

## Health Check

```
GET /health
```

Returns application status.

---

# 📊 Workflow

```
Upload Transcript
        │
        ▼
Meeting Processor
        │
        ▼
Text Cleaning
        │
        ▼
Chunking
        │
        ▼
Google Embeddings
        │
        ▼
FAISS Vector Store
        │
        ▼
Google Gemini
        │
        ├────────► Summary
        ├────────► Action Items
        ├────────► Decisions
        ├────────► Risks
        ├────────► Keywords
        └────────► Chat
```

---

# 📷 Screenshots

You can add screenshots after running the application.

Example

```
screenshots/

Home.png

Summary.png

Chat.png

ActionItems.png
```

---

# 🎯 Future Improvements

- Speaker identification
- Audio meeting transcription
- Live meeting assistant
- Multiple meeting history
- Authentication
- User dashboard
- PDF report export
- Microsoft Teams integration
- Zoom integration
- Google Meet integration
- Docker deployment
- Cloud deployment (AWS/Azure/GCP)

---

# 📚 Learning Outcomes

This project demonstrates:

- FastAPI REST API Development
- Streamlit Dashboard Development
- Google Gemini API Integration
- LangChain
- Retrieval-Augmented Generation (RAG)
- FAISS Vector Database
- Semantic Search
- Prompt Engineering
- Document Processing
- AI-powered Business Applications

---

# 🧪 Sample Meeting Transcript

```text
Project: AI Resume Screener

Participants:
Harsh
Rahul
Priya

Discussion:

Harsh explained the project architecture.

Rahul suggested ATS Score.

Priya suggested Resume Ranking.

Action Items

Harsh:
Implement ATS Score

Rahul:
Testing

Priya:
Documentation

Deadline:
Friday
```

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push the branch
5. Create a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Harsh Chauhan**

AI & Backend Developer

### Skills

- Python
- FastAPI
- Artificial Intelligence
- Machine Learning
- LangChain
- Google Gemini
- Retrieval-Augmented Generation (RAG)
- Streamlit
- FAISS

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
