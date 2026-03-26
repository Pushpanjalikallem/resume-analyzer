import streamlit as st
import PyPDF2
import re

# ✅ Page config
st.set_page_config(page_title="Resume Analyzer", page_icon="📄", layout="wide")

# ✅ Sidebar
st.sidebar.title("📌 Resume Analyzer")
st.sidebar.write("Upload your resume and get smart insights")
uploaded_file = st.sidebar.file_uploader("Upload PDF", type=["pdf"])

# ✅ Title
st.title("🚀 Smart Resume Analyzer")
st.markdown("---")

# ✅ Skills List
skills_list = [
    "Python", "Java", "C++", "C language",
    "Verilog", "MATLAB", "IoT", "Embedded",
    "Machine Learning",
    "communication", "problem solving",
    "customer handling", "leadership",
    "teamwork", "English", "Telugu"
]

if uploaded_file is not None:
    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()

    # ✅ Clean text
    cleaned_text = re.sub(r'\s+', ' ', text)

    # 🔹 Layout using columns
    col1, col2 = st.columns([2, 1])

    # 📄 LEFT SIDE → Resume Content
    with col1:
        st.subheader("📄 Resume Content")
        st.text_area("", cleaned_text, height=400)

    # 📊 RIGHT SIDE → Skills + Score
    with col2:
        # ✅ Skill Detection
        found_skills = []
        for skill in skills_list:
            pattern = r"\b" + re.escape(skill.lower()) + r"\b"
            if re.search(pattern, cleaned_text.lower()):
                found_skills.append(skill)

        st.subheader("🔥 Skills")

        if found_skills:
            for skill in found_skills:
                st.success(skill)
        else:
            st.warning("No skills detected")

        # ✅ Resume Score
        score = 0

        if len(found_skills) >= 5:
            score += 40
        elif len(found_skills) >= 3:
            score += 25
        else:
            score += 10

        if "Python" in found_skills or "Java" in found_skills:
            score += 20

        if "communication" in found_skills:
            score += 20

        if "teamwork" in found_skills:
            score += 20

        st.subheader("📊 Score")
        st.progress(score)
        st.write(f"{score}/100")

    st.markdown("---")

    # 💡 Suggestions + Role (Full width)
    col3, col4 = st.columns(2)

    # 💡 Suggestions
    with col3:
        st.subheader("💡 Suggestions")

        if len(found_skills) < 3:
            st.warning("Add more technical skills")

        if "Python" not in found_skills:
            st.warning("Learn Python")

        if "communication" not in found_skills:
            st.warning("Improve communication")

        if "teamwork" not in found_skills:
            st.warning("Add teamwork experience")

        if score > 70:
            st.success("Great Resume 👍")
        else:
            st.info("Needs improvement 🚀")

    # 🎯 Role Prediction
    with col4:
        st.subheader("🎯 Job Role")

        role = "Not determined"

        if "Python" in found_skills and "Machine Learning" in found_skills:
            role = "Data Analyst / AI Engineer"

        elif "Verilog" in found_skills or "Embedded" in found_skills:
            role = "Embedded Systems Engineer"

        elif "Java" in found_skills or "C++" in found_skills:
            role = "Software Engineer"

        elif "communication" in found_skills and "customer handling" in found_skills:
            role = "Customer Support"

        st.success(role)

else:
    st.info("👈 Upload your resume from the sidebar to begin")