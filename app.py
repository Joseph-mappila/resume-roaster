import streamlit as st
import google.generativeai as genai
st.set_page_config(page_title="ResumeRoast AI", page_icon="🔥", layout="centered")

st.title("🔥 ResumeRoast AI")
st.markdown("**Stop getting rejected by algorithms.** Paste your resume below and our AI will give you an instant Applicant Tracking System (ATS) score and actionable feedback.")

with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("Enter your Google Gemini API Key:", type="password")
    st.markdown("[Get a free API key here](https://aistudio.google.com/app/apikey)")

resume_text = st.text_area("📋 Paste your resume text here:", height=300)

if st.button("Critique My Resume 🚀"):
    if not api_key:
        st.error("Please enter your API Key in the sidebar first!")
    elif not resume_text.strip():
        st.warning("Please paste some resume text to analyze.")
    else:
        with st.spinner("🤖 AI is reading your resume..."):
            try:
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel('gemini-1.5-flash')
                prompt = f"Act as a strict ATS and expert tech recruiter. Critique this resume. Give an ATS match score out of 100, 3 strengths, 3 weaknesses, and a 3-step action plan to fix it. Here is the resume: {resume_text}"
                response = model.generate_content(prompt)
                
                st.success("Analysis Complete!")
                st.markdown("---")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"An error occurred: {e}")