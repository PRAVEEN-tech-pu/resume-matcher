# 🤖 AI Resume Matcher

**AI-powered tool** to compare resumes with job descriptions using **Semantic Similarity (Sentence-BERT)**.  
Get a match score, missing skills, and persistent history—with **auto-GPU acceleration**.

---

## ✨ Features

- 🎯 **Smart Matching**: Understands context, not just keywords.
- 🏷️ **Skill Analysis**: Shows what you have vs. what you're missing.
- 💾 **History**: Saves every match to a local SQLite database.
- ⚡ **GPU Ready**: Auto-detects NVIDIA CUDA (falls back to CPU).
- 🧹 **Clean UI**: Glass-morphism theme with instant feedback.

---

## 🛠️ Tech Stack

**Backend:** FastAPI, PyTorch, Sentence-Transformers, PyPDF2, SQLite  
**Frontend:** HTML, CSS (Bootstrap), Vanilla JS

---


## 🏗️ Architecture

Frontend (HTML/CSS/JS)
     ↓
FastAPI Server
     ↓
┌────┴────┐
↓         ↓
PDF Parser  AI Matcher
(PyPDF2)    (Sentence-BERT)
↓         ↓
└────┬────┘
     ↓
SQLite Database



## 🚀 Quick Setup (5 Minutes)

```bash
# 1. Clone the repo
git clone https://github.com/PRAVEEN-tech-pu/resume-matcher.git
cd ai-resume-matcher

# 2. Create & activate virtual environment
python -m venv venv
venv\Scripts\activate.bat        # Windows
# source venv/bin/activate      # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# 4. Run the server
venv\Scripts\python -m uvicorn backend.app:app --reload


📂 Project Structure
  resume-matcher/
├── backend/
│   ├── app.py               # FastAPI endpoints
│   ├── matcher.py           # AI model & skill extraction
│   ├── parser.py            # PDF text extraction
│   └── database.py          # SQLite operations
├── frontend/
│   └── index.html           # (Legacy) Main UI file
├── uploads/                 # Temporary folder for PDFs
├── test.html                # Production UI file
├── requirements.txt         # Python dependencies
├── .gitignore               # Files ignored by Git
└── README.md                # This file


🧪 How to Use

1. Upload your resume (PDF format).
2. Paste the job description in the text area.
3. Click "Analyze Match".
4. View your Match Score, Skills You Have, and Skills to Add.
5. Click "View History" to see all past matches.
6. Click "Clear Form" to start a fresh analysis.


🔮 Future Scope

· Deploy backend to Hugging Face Spaces / Render.
· Add support for DOCX and TXT file formats.
· Integrate with LinkedIn API to auto-import profiles.
· Add PDF report generation for download.
· Implement user authentication to separate histories.


👤 Author

Praveen Vaddar
📧 praveenvaddar90@gmail.com

