import streamlit as st

from parser import extract_text_from_pdf
from matcher import analyze_resume_against_job
from utils import normalize_whitespace

st.set_page_config(page_title="Resume Analyzer", page_icon="📄", layout="wide")

st.title("📄 Resume Analyzer")
st.write("Upload a PDF resume and paste a job description to get a match score.")

uploaded_file = st.file_uploader("Upload resume (PDF only)", type=["pdf"])
job_description = st.text_area("Paste the job description here", height=250)

if st.button("Analyze Resume"):
    if uploaded_file is None:
        st.error("Please upload a PDF resume.")
    elif not job_description.strip():
        st.error("Please paste a job description.")
    else:
        with st.spinner("Reading resume and analyzing match..."):
            resume_text = extract_text_from_pdf(uploaded_file)

            if not resume_text.strip():
                st.error("Could not extract text from the PDF. Try another PDF.")
            else:
                result = analyze_resume_against_job(
                    resume_text=normalize_whitespace(resume_text),
                    job_text=normalize_whitespace(job_description),
                )

                st.success("Analysis complete!")

                col1, col2, col3 = st.columns(3)
                col1.metric("Match Score", f"{result['match_score']}%")
                col2.metric("Matched Skills", len(result["matched_skills"]))
                col3.metric("Missing Skills", len(result["missing_skills"]))

                st.subheader("Matched Skills")
                if result["matched_skills"]:
                    st.write(", ".join(result["matched_skills"]))
                else:
                    st.write("No matched skills found.")

                st.subheader("Missing Skills")
                if result["missing_skills"]:
                    st.write(", ".join(result["missing_skills"]))
                else:
                    st.write("No missing skills found.")

                st.subheader("Resume Preview")
                st.text_area("Extracted resume text", result["resume_preview"], height=250)

                st.subheader("Job Description Preview")
                st.text_area("Cleaned job description", result["job_preview"], height=250)