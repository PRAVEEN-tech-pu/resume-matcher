# app.py
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
import shutil
from backend.parser import extract_text_from_pdf
from backend.matcher import calculate_match_score, find_missing_skills
from backend.database import init_db, save_match, get_all_matches, delete_all_matches

# Initialize the database when the server starts
init_db()

app = FastAPI(title="Resume Matcher AI", description="Match your resume with job descriptions!")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

@app.get("/")
def root():
    return {"message": "Resume Matcher API is running! 🚀"}

# --- NEW: Get History Endpoint ---
@app.get("/history")
def get_history():
    """Return all past matches from the database."""
    matches = get_all_matches()
    return {"matches": matches}

# --- NEW: Delete History Endpoint (optional) ---
@app.delete("/history")
def clear_history():
    """Delete all history."""
    delete_all_matches()
    return {"message": "History cleared!"}

@app.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    # 1. Save the uploaded PDF
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # 2. Extract text from PDF
    resume_text = extract_text_from_pdf(file_path)
    
    # 3. Check for errors
    if "Error" in resume_text or "Warning" in resume_text:
        os.remove(file_path)
        return JSONResponse(status_code=400, content={"error": resume_text})
    
    # 4. Calculate match score
    score = calculate_match_score(resume_text, job_description)
    
    # 5. Find missing skills
    skill_results = find_missing_skills(resume_text, job_description)
    
    # 6. Clean up temporary file
    os.remove(file_path)
    
    # 7. --- SAVE TO DATABASE ---
    resume_preview = resume_text[:300] + "..." if len(resume_text) > 300 else resume_text
    save_match(
        filename=file.filename,
        job_description=job_description,
        match_score=score,
        common_skills=skill_results["common"],
        missing_skills=skill_results["missing"],
        resume_preview=resume_preview
    )
    
    # 8. Return the result
    return {
        "filename": file.filename,
        "match_score": score,
        "resume_text_preview": resume_preview,
        "common_skills": skill_results["common"],
        "missing_skills": skill_results["missing"]
    }