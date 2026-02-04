import io
# from pypdf import PdfReader
# import docx

def read_pdf(file) -> str:
    """Extracts text from a PDF file."""
    try:
        from pypdf import PdfReader
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

def read_docx(file) -> str:
    """Extracts text from a DOCX file."""
    try:
        import docx
        doc = docx.Document(file)
        text = []
        for para in doc.paragraphs:
            text.append(para.text)
        return "\n".join(text)
    except ImportError:
        return "Error: python-docx library not available or broken."
    except Exception as e:
        return f"Error reading DOCX: {str(e)}"

def read_txt(file) -> str:
    """Extracts text from a TXT file."""
    try:
        return file.getvalue().decode("utf-8")
    except Exception as e:
        return f"Error reading TXT: {str(e)}"

def process_uploaded_file(uploaded_file):
    """Router to handle different file types."""
    if uploaded_file is None:
        return None
    
    file_type = uploaded_file.name.split('.')[-1].lower()
    
    if file_type == 'pdf':
        return read_pdf(uploaded_file)
    elif file_type in ['docx', 'doc']:
        return read_docx(uploaded_file)
    elif file_type == 'txt':
        return read_txt(uploaded_file)
    else:
        return "Unsupported file format."
