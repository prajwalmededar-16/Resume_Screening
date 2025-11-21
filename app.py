# app.py
import streamlit as st
import pandas as pd
from similarity import process_resumes
from preprocessing import safe_nltk_setup
import base64

# Ensure NLTK/spacy resources exist
safe_nltk_setup()

st.set_page_config(page_title="Automated Resume Screening", layout="wide")

st.title("Automated Resume Screening System")
st.markdown("Upload a job description and multiple resumes (PDF/DOCX). The app ranks resumes by similarity to the JD.")

with st.expander("How it works"):
    st.write("""
    - Extract text from PDF/DOCX resumes  
    - Preprocess (lowercase, remove noise, lemmatize)  
    - Represent text using TF-IDF (unigrams + bigrams)  
    - Compute cosine similarity between JD and each resume  
    - Show ranked results with extracted skills and experience
    """)

st.header("1) Job Description")
job_description = st.text_area("Paste the job description here", height=220)

st.header("2) Upload Resumes")
uploaded_files = st.file_uploader("Choose resume files (PDF/DOCX)", type=['pdf', 'docx'], accept_multiple_files=True)

min_score_display = st.slider("Minimum score to display (percent)", min_value=0, max_value=100, value=0)

if st.button("Screen Resumes"):
    if not job_description:
        st.error("Please paste a job description.")
    elif not uploaded_files:
        st.error("Please upload one or more resumes.")
    else:
        with st.spinner("Processing resumes..."):
            results = process_resumes(job_description, uploaded_files)

        # Convert to DataFrame
        df = pd.DataFrame(results)
        # filter by min_score_display
        df = df[df['score'] >= float(min_score_display)]
        if df.empty:
            st.warning("No resumes passed the minimum score filter.")
        else:
            st.header("Screening Results")
            st.dataframe(df[['filename', 'score', 'experience', 'skills', 'status']].reset_index(drop=True))

            # Download CSV
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("Download results (CSV)", csv, "screening_results.csv", "text/csv")

            # Show top n summary
            st.subheader("Top candidates")
            topk = st.number_input("Show top k candidates", min_value=1, max_value=len(df), value=min(5, len(df)))
            st.table(df.head(topk)[['filename','score','skills','experience']].reset_index(drop=True))

            # Simple bar chart of scores
            st.subheader("Score distribution")
            st.bar_chart(df.set_index('filename')['score'])

st.markdown("---")
st.caption("Built using TF-IDF + cosine similarity. For production: replace TF-IDF with BERT embeddings or a learned matcher and add bias-mitigation checks.")
