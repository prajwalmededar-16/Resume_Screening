# Automated Resume Screening (Lightweight TF-IDF baseline)

## Setup
1. Create a virtualenv and activate it:
   - `python -m venv venv`
   - `source venv/bin/activate` (Linux/macOS) or `venv\Scripts\activate` (Windows)

2. Install requirements:
   - `pip install -r requirements.txt`

3. Download spaCy english model:
   - `python -m spacy download en_core_web_sm`
   (The app tries to download required NLTK/spaCy packages on first run.)

## Run
From the project root:

resume-screening/
├─ app.py
├─ resume_parser.py
├─ preprocessing.py
├─ features.py
├─ similarity.py
├─ utils.py
├─ models/
├─ requirements.txt
├─ README.md

