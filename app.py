import streamlit as st
from utils.pdf_parser import extract_text_from_pdf
from utils.skill_extractor import extract_skills
from utils.ats_score import calculate_ats_score
from utils.semantic_match import semantic_similarity
from utils.resume_feedback import generate_feedback
from utils.gemini_helper import analyze_resume

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ----------------------------
# Title
# ----------------------------
st.title("📄 AI Resume Analyzer & Interview Coach")
st.write("Upload your resume and compare it with a job description using AI.")

st.divider()

# ----------------------------
# Resume Upload
# ----------------------------
uploaded_file = st.file_uploader(
    "📤 Upload Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("✅ Resume uploaded successfully!")

    # Extract Resume Text
    text = extract_text_from_pdf(uploaded_file)

    st.subheader("📄 Extracted Resume")
    st.text_area(
        "Resume Content",
        text,
        height=300
    )

    st.divider()

    # ----------------------------
    # Extract Skills
    # ----------------------------
    skills = extract_skills(text)

    st.subheader("🎯 Skills Found")

    if skills:
        for skill in skills:
            st.success(skill)
    else:
        st.warning("No skills detected.")

    st.divider()

    # ----------------------------
    # Job Description
    # ----------------------------
    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the Job Description",
        height=220
    )

    # ----------------------------
    # Analyze
    # ----------------------------
    if job_description.strip():

        # ATS Score
        score, matched, missing = calculate_ats_score(
            text,
            job_description
        )

        st.subheader("📊 ATS Resume Score")
        st.progress(score / 100)
        st.metric("ATS Score", f"{score}%")

        st.divider()

        # Semantic Match
        similarity = semantic_similarity(
            text,
            job_description
        )

        ai_score = round(similarity * 100, 2)

        st.subheader("🤖 AI Semantic Match")
        st.progress(similarity)
        st.metric("AI Match", f"{ai_score}%")

        st.divider()

        # Matched Skills
        st.subheader("✅ Matched Skills")

        if matched:
            for skill in matched:
                st.success(skill)
        else:
            st.warning("No matching skills found.")

        # Missing Skills
        st.subheader("❌ Missing Skills")

        if missing:
            for skill in missing:
                st.error(skill)
        else:
            st.success("No missing skills 🎉")

        st.divider()

        # Resume Feedback
        strengths, improvements = generate_feedback(
            text,
            missing
        )

        st.subheader("📈 Resume Feedback")

        col1, col2 = st.columns(2)

        with col1:
            st.success("Strengths")

            for strength in strengths:
                st.success(strength)

        with col2:
            st.error("Areas to Improve")

            for improvement in improvements:
                st.error(improvement)

        st.divider()

        # Gemini AI
        if st.button("🤖 Generate AI Feedback"):

            with st.spinner("Analyzing Resume with Gemini..."):
                feedback = analyze_resume(
                    text,
                    job_description
                )

            st.subheader("🤖 AI Career Coach")

            st.markdown(feedback)