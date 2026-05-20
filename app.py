import streamlit as st
import google.generativeai as genai
import PyPDF2

st.set_page_config(page_title="ResumeRoast AI", page_icon="🔥", layout="centered")

st.title("🔥 ResumeRoast AI")
st.markdown("**Stop getting rejected by algorithms.** Upload your resume below and our AI will give you an instant Applicant Tracking System (ATS) score and actionable feedback.")

with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("Enter your Google Gemini API Key:", type="password")
    st.markdown("[Get a free API key here](https://aistudio.google.com/app/apikey)")

# NEW: File Uploader instead of Text Area
uploaded_file = st.file_uploader("📄 Upload your resume (PDF)", type=["pdf"])

if st.button("Critique My Resume 🚀"):
    if not api_key:
        st.error("Please enter your API Key in the sidebar first!")
    elif uploaded_file is None:
        st.warning("Please upload a PDF resume to analyze.")
    else:
        with st.spinner("🤖 AI is reading your resume..."):
            try:
                # Extract text from the uploaded PDF
                pdf_reader = PyPDF2.PdfReader(uploaded_file)
                resume_text = ""
                for page in pdf_reader.pages:
                    resume_text += page.extract_text()

                # Send it to the AI
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel('gemini-1.5-flash')
                prompt = f"Act as a strict ATS and expert tech recruiter. Critique this resume. Give an ATS match score out of 100, 3 strengths, 3 weaknesses, and a 3-step action plan to fix it. Here is the resume: {resume_text}"
                response = model.generate_content(prompt)
                
                st.success("Analysis Complete!")
                st.markdown("---")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"An error occurred: {e}")
