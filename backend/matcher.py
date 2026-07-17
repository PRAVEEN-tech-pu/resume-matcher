# matcher.py
# This is our "AI Brain" that compares two pieces of text and gives a score!

from sentence_transformers import SentenceTransformer, util
import time

# Step 1: Load the AI Model (The "Smart Toddler")
# This is where the magic happens. The first time we run this, 
# it will download a 90MB file from the internet (just like we did earlier).
# It will take about 10-20 seconds to load. Be patient!
print("🧠 Loading the AI Brain... This might take 10-20 seconds the first time.")
model = SentenceTransformer('all-MiniLM-L6-v2')
print("✅ AI Brain is ready!\n")

def calculate_match_score(resume_text, job_description):
    """
    This function takes:
    - resume_text: The text we extracted from the PDF
    - job_description: The text the user pastes (like "We need a Python developer")
    
    It returns:
    - A match percentage (like 78.5)
    """
    
    # If either text is empty, we can't compare anything!
    if not resume_text or not job_description:
        return 0.0
    
    # Step 2: Convert both texts into "Secret Number Codes" (Embeddings)
    # The model reads the meaning of the words, not just the words themselves.
    # "I love pizza" and "I love pasta" will have VERY SIMILAR codes 
    # because they are about food and liking things.
    resume_embedding = model.encode(resume_text, convert_to_tensor=True)
    job_embedding = model.encode(job_description, convert_to_tensor=True)
    
    # Step 3: Compare the two codes (Cosine Similarity)
    # This tells us how "close" or "far" the two texts are.
    # 1.0 = exactly the same meaning, 0.0 = completely different topics.
    similarity_score = util.cos_sim(resume_embedding, job_embedding).item()
    
    # Step 4: Convert the score into a percentage (like 0.78 -> 78%)
    match_percentage = round(similarity_score * 100, 2)
    
    return match_percentage


# ----------------------------------------------------------------------
# TESTING SECTION: Let's test our AI Brain with a fake example!
# ----------------------------------------------------------------------

if __name__ == "__main__":
    print("=" * 50)
    print("🧪 TESTING THE AI BRAIN")
    print("=" * 50)
    
    # Example 1: Two very similar texts
    text_a = "I am a Python developer with experience in machine learning."
    text_b = "We need a Python developer who knows machine learning."
    
    score1 = calculate_match_score(text_a, text_b)
    print(f"\n📝 Test 1 (Similar texts):")
    print(f"   Text A: {text_a}")
    print(f"   Text B: {text_b}")
    print(f"   🎯 Match Score: {score1}%")
    
    # Example 2: Two very different texts
    text_c = "I am a chef who makes delicious pizzas."
    text_d = "We need a software engineer for web development."
    
    score2 = calculate_match_score(text_c, text_d)
    print(f"\n📝 Test 2 (Different texts):")
    print(f"   Text C: {text_c}")
    print(f"   Text D: {text_d}")
    print(f"   🎯 Match Score: {score2}%")
    
    print("\n" + "=" * 50)
    print("✅ AI Brain test complete!")
    print("=" * 50)



    # ==============================================
# SKILLS EXTRACTION (The "Missing Skills" Feature)
# ==============================================

# A list of common tech skills (we will check if these appear in the text)
COMMON_SKILLS = [
    "python", "java", "c++", "c#", "javascript", "typescript", "html", "css",
    "sql", "mysql", "postgresql", "mongodb", "redis", 
    "docker", "kubernetes", "aws", "azure", "gcp", "linux", "git",
    "machine learning", "deep learning", "nlp", "computer vision", "pytorch", "tensorflow",
    "flask", "django", "fastapi", "react", "angular", "vue",
    "data analysis", "pandas", "numpy", "scikit-learn",
    "agile", "scrum", "jenkins", "ci/cd", "terraform",
    "ai", "artificial intelligence", "ml", "machine learning", "deep learning", "nlp", "computer vision"
]

def extract_skills(text):
    """
    Takes a piece of text and returns a list of skills found in it.
    """
    text_lower = text.lower()
    found_skills = []
    for skill in COMMON_SKILLS:
        if skill in text_lower:
            found_skills.append(skill.title())  # Capitalize for display
    return found_skills

def find_missing_skills(resume_text, job_description):
    """
    Compares the skills in the resume vs the job description.
    Returns: (skills_you_have, skills_you_are_missing)
    """
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)
    
    # Find skills that are in the job but NOT in the resume
    missing_skills = list(set(job_skills) - set(resume_skills))
    # Find skills that are in both
    common_skills = list(set(resume_skills) & set(job_skills))
    
    return {
        "common": common_skills,
        "missing": missing_skills
    }