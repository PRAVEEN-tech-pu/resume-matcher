# database.py
import sqlite3
import json
from datetime import datetime
import os

DB_PATH = "history.db"

def get_connection():
    """Create a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # This lets us access columns by name (like dict)
    return conn

def init_db():
    """Create the 'matches' table if it doesn't exist."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS matches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            job_description TEXT,
            match_score REAL,
            common_skills TEXT,
            missing_skills TEXT,
            resume_preview TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized (history.db)")

def save_match(filename, job_description, match_score, common_skills, missing_skills, resume_preview):
    """Save a match result to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Convert lists to JSON strings so we can store them easily
    common_skills_json = json.dumps(common_skills)
    missing_skills_json = json.dumps(missing_skills)
    
    cursor.execute('''
        INSERT INTO matches 
        (filename, job_description, match_score, common_skills, missing_skills, resume_preview)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (filename, job_description, match_score, common_skills_json, missing_skills_json, resume_preview))
    
    conn.commit()
    conn.close()
    print(f"✅ Match saved to database (Score: {match_score}%)")

def get_all_matches():
    """Fetch all matches from the database, ordered by newest first."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM matches ORDER BY created_at DESC')
    rows = cursor.fetchall()
    
    conn.close()
    
    # Convert rows to list of dicts
    result = []
    for row in rows:
        result.append({
            "id": row["id"],
            "filename": row["filename"],
            "job_description": row["job_description"],
            "match_score": row["match_score"],
            "common_skills": json.loads(row["common_skills"]),
            "missing_skills": json.loads(row["missing_skills"]),
            "resume_preview": row["resume_preview"],
            "created_at": row["created_at"]
        })
    return result

def delete_all_matches():
    """Delete all history (optional)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM matches')
    conn.commit()
    conn.close()
    print("🗑️ All matches deleted")