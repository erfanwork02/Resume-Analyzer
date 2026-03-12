import pdfplumber # type: ignore


def extract_text_from_pdf(uploaded_file) -> str:
    """
    Extract text from an uploaded PDF file using pdfplumber.
    Returns a single string containing text from all pages.
    """
    text_chunks = []

    try:
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_chunks.append(page_text)
    except Exception:
        return ""

    return "\n".join(text_chunks)