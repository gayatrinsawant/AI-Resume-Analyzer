from utils.gemini_helper import model


def generate_interview_questions(resume_text, job_description):

    prompt = f"""
You are a Senior Technical Interviewer.

Based on the following resume and job description, generate:

1. Five HR interview questions
2. Five Technical interview questions
3. Five Coding interview questions
4. Difficulty level (Easy/Medium/Hard)
5. Tips for cracking the interview

Resume:
{resume_text}

Job Description:
{job_description}

Format everything nicely in Markdown.
"""

    try:
        print("🚀 Sending interview request to Gemini...")

        response = model.generate_content(prompt)

        print("✅ Interview response received.")

        if hasattr(response, "text") and response.text:
            return response.text

        return "⚠️ Gemini returned an empty response."

    except Exception as e:
        print("❌ Interview Coach Error:", e)
        return f"Error: {e}"