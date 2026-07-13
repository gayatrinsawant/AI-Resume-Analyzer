from utils.gemini_helper import model


def generate_cover_letter(resume_text, job_description):
    prompt = f"""
You are an expert HR recruiter.

Write a professional, personalized cover letter based on the following resume and job description.

Resume:
{resume_text}

Job Description:
{job_description}

Requirements:
- Keep it within 300–400 words.
- Make it professional and ATS-friendly.
- Mention the candidate's strengths.
- Highlight relevant technical skills.
- End with a professional closing.
- Format it using Markdown.
"""

    try:
        response = model.generate_content(prompt)

        if hasattr(response, "text") and response.text:
            return response.text

        return "⚠️ Gemini returned an empty response."

    except Exception as e:
        return f"❌ Error: {str(e)}"