import streamlit as st

from utils.pdf_parser import extract_text_from_pdf
from utils.skill_extractor import extract_skills
from utils.ats_score import calculate_ats_score
from utils.semantic_match import semantic_similarity
from utils.resume_feedback import generate_feedback
from utils.gemini_helper import analyze_resume
from utils.interview_coach import generate_interview_questions
from utils.cover_letter import generate_cover_letter

# =====================================================
# Page Configuration
# =====================================================
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# =====================================================
# Sidebar
# =====================================================
with st.sidebar:

    st.title("📄 AI Resume Analyzer")

    st.markdown("---")

    st.info("""
### Features

✅ ATS Resume Score

✅ AI Semantic Match

✅ Skill Analysis

✅ Resume Feedback

✅ AI Career Coach

✅ AI Interview Coach

✅ AI Cover Letter Generator
""")

    st.markdown("---")
    
# =====================================================
# Main Title
# =====================================================
st.title("📄 AI Resume Analyzer & Interview Coach")

st.write(
    """
Upload your resume and compare it with a Job Description.

This application provides:

- 📊 ATS Resume Score
- 🤖 AI Semantic Match
- 🎯 Skill Analysis
- 📈 Resume Feedback
- 💼 AI Career Coach
- 🎤 AI Interview Coach
- 📝 AI Cover Letter Generator
"""
)

st.divider()

# =====================================================
# Resume Upload
# =====================================================
uploaded_file = st.file_uploader(
    "📤 Upload Resume (PDF)",
    type=["pdf"]
)

# =====================================================
# Main Application
# =====================================================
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

    # =====================================================
    # Skill Extraction
    # =====================================================
    skills = extract_skills(text)

    st.subheader("🎯 Skills Found")

    if skills:

        cols = st.columns(3)

        for i, skill in enumerate(skills):
            cols[i % 3].success(skill)

    else:
        st.warning("No skills detected.")

    st.divider()

    # =====================================================
    # Job Description
    # =====================================================
    job_description = st.text_area(
        "💼 Paste Job Description",
        height=220
    )

    # =====================================================
    # Run Analysis
    # =====================================================
    if job_description.strip():

        tab1, tab2, tab3, tab4 = st.tabs([
            "📄 Resume Analysis",
            "🤖 AI Career Coach",
            "🎤 Interview Coach",
            "📝 Cover Letter"
        ])

        # =====================================================
        # Resume Analysis
        # =====================================================
        with tab1:

            score, matched, missing = calculate_ats_score(
                text,
                job_description
            )

            st.subheader("📊 ATS Resume Score")
            st.progress(score / 100)
            st.metric("ATS Score", f"{score}%")

            st.divider()

            similarity = semantic_similarity(
                text,
                job_description
            )

            ai_score = round(similarity * 100, 2)

            st.subheader("🤖 AI Semantic Match")
            st.progress(similarity)
            st.metric("AI Match", f"{ai_score}%")

            st.divider()

            st.subheader("✅ Matched Skills")

            if matched:
                for skill in matched:
                    st.success(skill)
            else:
                st.warning("No matching skills found.")

            st.subheader("❌ Missing Skills")

            if missing:
                for skill in missing:
                    st.error(skill)
            else:
                st.success("No missing skills 🎉")

            st.divider()

            strengths, improvements = generate_feedback(
                text,
                missing
            )

            st.subheader("📈 Resume Feedback")

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("### ✅ Strengths")

                for strength in strengths:
                    st.success(strength)

            with col2:

                st.markdown("### ⚠️ Areas to Improve")

                for improvement in improvements:
                    st.error(improvement)

        # =====================================================
        # AI Career Coach
        # =====================================================
        with tab2:

            st.subheader("🤖 AI Career Coach")

            if st.button("✨ Generate AI Feedback"):

                with st.spinner("Analyzing Resume..."):

                    feedback = analyze_resume(
                        text,
                        job_description
                    )

                st.success("Analysis Complete!")

                st.markdown(feedback)

        # =====================================================
        # Interview Coach
        # =====================================================
        with tab3:

            st.subheader("🎤 AI Interview Coach")

            if st.button("🚀 Generate Interview Questions"):

                with st.spinner("Generating Questions..."):

                    questions = generate_interview_questions(
                        text,
                        job_description
                    )

                st.success("Interview Questions Generated!")

                st.markdown(questions)

        # =====================================================
        # Cover Letter
        # =====================================================
        with tab4:

            st.subheader("📝 AI Cover Letter Generator")

            if st.button("📝 Generate Cover Letter"):

                with st.spinner("Generating Cover Letter..."):

                    letter = generate_cover_letter(
                        text,
                        job_description
                    )

                st.success("Cover Letter Generated!")

                st.markdown(letter)