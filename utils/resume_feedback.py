from utils.skill_extractor import extract_skills

def generate_feedback(resume_text, missing_skills):

    skills = extract_skills(resume_text)

    strengths = []
    improvements = []

    # Strengths
    if len(skills) >= 10:
        strengths.append("Strong technical skill set.")

    if "Python" in skills:
        strengths.append("Good Python programming knowledge.")

    if "React.js" in skills or "React" in skills:
        strengths.append("Experience with modern frontend development.")

    if "Node.js" in skills:
        strengths.append("Backend development experience.")

    if "Git" in skills:
        strengths.append("Version control knowledge.")

    # Improvements
    for skill in missing_skills:
        improvements.append(f"Consider learning {skill}")

    if "Machine Learning" not in skills:
        improvements.append("Build at least one Machine Learning project.")

    if "Docker" not in skills:
        improvements.append("Learn Docker for deployment.")

    if "AWS" not in skills:
        improvements.append("Learn basic AWS cloud services.")

    return strengths, improvements