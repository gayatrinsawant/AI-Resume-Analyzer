import os
from dotenv import load_dotenv
import google.generativeai as genai

# -----------------------------------
# Load Environment Variables
# -----------------------------------
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print("API Key Loaded:", bool(api_key))

if api_key:
    print("API Key Prefix:", api_key[:8] + "...")

if not api_key:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file")

# -----------------------------------
# Configure Gemini
# -----------------------------------
genai.configure(api_key=api_key)

# -----------------------------------
# Initialize Gemini Model
# -----------------------------------
model = genai.GenerativeModel("gemini-2.5-flash")


# -----------------------------------
# Resume Analysis Function
# -----------------------------------
def analyze_resume(resume_text, job_description):
    """
    Analyze the resume against a job description
    and return AI-generated feedback.
    """

    prompt = f"""
You are an expert AI Career Coach.

Analyze the following resume against the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Provide the following in Markdown format:

# Resume Strengths
- Mention the candidate's strengths.

# Resume Weaknesses
- Mention weak areas.

# Missing Skills
- List important missing skills.

# ATS Improvement Tips
- Suggest improvements to increase ATS score.

# Interview Questions
- Generate 3 personalized interview questions.

# Overall Recommendation
- Give a final hiring recommendation in 4-5 lines.
"""

    try:
        print("Sending request to Gemini...")

        response = model.generate_content(prompt)

        print("Response received from Gemini.")

        if hasattr(response, "text") and response.text:
            print("✅ Gemini response generated successfully.")
            return response.text

        return "⚠️ Gemini returned an empty response."

    except Exception as e:
        print("❌ Gemini Error:", str(e))

        return f"""
# ❌ Gemini Error

Unable to generate AI feedback.

### Reason

{str(e)}
"""