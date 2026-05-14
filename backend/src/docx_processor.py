import os
import shutil
from docx2pdf import convert
from src.preprocessor import pdf_to_images

def docx_to_images(docx_path: str):
    """
    Converts a .docx file to a list of PIL Images.
    Uses docx2pdf to convert to a temporary PDF, then pdf_to_images.
    Note: Requires Microsoft Word to be installed on Windows.
    """
    temp_pdf = docx_path.replace(".docx", "_temp.pdf")
    try:
        print(f"Converting {docx_path} to PDF...")
        # docx2pdf.convert can take a while
        convert(docx_path, temp_pdf)
        
        if not os.path.exists(temp_pdf):
            print("Failed to create temporary PDF.")
            return []
            
        images = pdf_to_images(temp_pdf)
        return images
    except Exception as e:
        print(f"Docx conversion failed: {e}")
        return []
    finally:
        if os.path.exists(temp_pdf):
            os.remove(temp_pdf)

def process_docx_fallback(docx_path: str):
    """
    Fallback method using python-docx to extract text directly if conversion fails.
    """
    from docx import Document
    try:
        doc = Document(docx_path)
        text = []
        for para in doc.paragraphs:
            text.append(para.text)
        return "\n".join(text)
    except Exception as e:
        print(f"Docx fallback failed: {e}")
        return ""
