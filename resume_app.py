import streamlit as st
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import PyPDF2

# Page Config
st.set_page_config(page_title="AI Resume Matcher", page_icon="📄", layout="wide")

def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

st.title("🎯 AI Resume & Job Description Matcher")
st.subheader("Check how well your resume matches the job requirements")

# Layout Columns
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📝 Job Description")
    jd_text = st.text_area("Paste the Job Description here...", height=300)

with col2:
    st.markdown("### 📤 Upload Resume")
    uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])
    
    resume_text = ""
    if uploaded_file is not None:
        resume_text = extract_text_from_pdf(uploaded_file)
        st.success("Resume uploaded successfully!")

# Analyze Button
if st.button("Analyze Match Score"):
    if jd_text and resume_text:
        with st.spinner('AI is analyzing the overlap...'):
            # Convert text to vectors
            content = [resume_text, jd_text]
            cv = CountVectorizer()
            matrix = cv.fit_transform(content)
            
            # Calculate Similarity Score
            similarity_matrix = cosine_similarity(matrix)
            match_percentage = round(similarity_matrix[0][1] * 100, 2)
            
            # Display Results
            st.divider()
            st.header(f"Match Score: {match_percentage}%")
            
            if match_percentage > 70:
                st.balloons()
                st.success("🔥 Strong Match! This resume aligns well with the job.")
            elif match_percentage > 40:
                st.warning("⚡ Average Match. Consider adding more keywords from the JD.")
            else:
                st.error("⚠️ Low Match. You need to customize your resume for this role.")
                
            # Extra Feature: Keyword check (Optional)
            st.info("💡 **Tip:** Recruiters look for specific skills mentioned in the JD. Ensure your resume contains the exact terminology used by the employer.")
    else:
        st.error("Please provide both a Job Description and a Resume.")
        #  streamlit run "D:\Saas\resume_app.py"   For running the code 