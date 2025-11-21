# similarity.py
from resume_parser import extract_text_from_file
from preprocessing import preprocess_text
from features import get_vectorizer, save_vectorizer
from utils import extract_skills, extract_experience
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def calculate_similarity(job_description, resumes_texts, persist_vectorizer=False):
    """
    job_description: str (preprocessed)
    resumes_texts: list of str (preprocessed)
    returns list of similarity scores aligned with resumes_texts (0..1)
    """
    documents = [job_description] + resumes_texts
    vectorizer = get_vectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)
    if persist_vectorizer:
        save_vectorizer(vectorizer)
    # compute cosine similarity: job (row 0) vs resumes (rows 1..)
    sims = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
    # clip nan
    sims = np.nan_to_num(sims)
    return sims

def process_resumes(job_description_raw, uploaded_files):
    """
    job_description_raw: string
    uploaded_files: list of uploaded file-like objects
    returns: list of dicts with filename, score (0-100), skills, experience, status
    """
    results = []
    # preprocess job description
    job_p = preprocess_text(job_description_raw)

    # read & preprocess resumes
    resumes = []
    meta = []
    for f in uploaded_files:
        try:
            text = extract_text_from_file(f)
            processed = preprocess_text(text)
            resumes.append(processed)
            meta.append({'filename': f.name, 'raw_text': text})
        except Exception as e:
            meta.append({'filename': f.name, 'raw_text': '', 'error': str(e)})
            resumes.append("")  # placeholder

    # compute similarity scores
    sims = calculate_similarity(job_p, resumes, persist_vectorizer=False)

    # assemble results
    for i, m in enumerate(meta):
        try:
            raw_text = m.get('raw_text', "")
            skills = extract_skills(raw_text)
            exp = extract_experience(raw_text)
            score_pct = float(sims[i]) * 100.0
            status = "Processed"
            if raw_text.strip() == "":
                status = "No text extracted"
            results.append({
                'filename': m.get('filename', f"file_{i}"),
                'score': round(score_pct, 2),
                'skills': skills,
                'experience': exp,
                'status': status
            })
        except Exception as e:
            results.append({
                'filename': m.get('filename', f"file_{i}"),
                'score': 0.0,
                'skills': [],
                'experience': 'Unknown',
                'status': f"Error: {str(e)}"
            })

    # sort by score desc
    results = sorted(results, key=lambda x: x['score'], reverse=True)
    return results
