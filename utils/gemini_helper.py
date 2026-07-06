import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_resume(resume_text, job_description):
    prompt = f"""
You are an expert AI career coach.

Resume:
{resume_text}

Job Description:
{job_description}

Analyze the resume and provide:
1. Resume strengths
2. Weaknesses
3. Missing skills
4. ATS improvement tips
5. Three personalized interview questions
6. Overall recommendation

Format the response using Markdown.
"""

    response = model.generate_content(prompt)
    return response.text