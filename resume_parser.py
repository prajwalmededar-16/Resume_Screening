# resume_parser.py
import io
import pdfplumber
import docx2txt

def extract_text_from_pdf_bytes(file_bytes):
    text = []
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text.append(page_text)
    except Exception:
        # fallback: try naive decode
        try:
            text.append(file_bytes.decode('utf-8', errors='ignore'))
        except Exception:
            pass
    return "\n".join(text)

def extract_text_from_docx_bytes(file_bytes):
    # docx2txt expects a path or file-like; write to BytesIO then read via docx2txt's method by saving temp file.
    # Simpler approach: write to temp file
    import tempfile
    with tempfile.NamedTemporaryFile(delete=True, suffix=".docx") as tmp:
        tmp.write(file_bytes)
        tmp.flush()
        text = docx2txt.process(tmp.name)
    return text or ""

def extract_text_from_file(uploaded_file):
    """
    uploaded_file: streamlit UploadedFile object (has .name and .read())
    returns plain text string
    """
    name = uploaded_file.name.lower()
    data = uploaded_file.read()
    if name.endswith(".pdf"):
        return extract_text_from_pdf_bytes(data)
    elif name.endswith(".docx"):
        return extract_text_from_docx_bytes(data)
    else:
        # try decode
        try:
            return data.decode('utf-8', errors='ignore')
        except Exception:
            return ""
