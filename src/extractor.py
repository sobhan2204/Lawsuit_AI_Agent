"""Task 1 - PDF text extraction"""

import pdfplumber
from pathlib import Path


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract text from PDF file.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        Extracted text as string
    """
    # Check if file exists
    if not Path(pdf_path).exists():
        raise FileNotFoundError(
            f"PDF file not found: {pdf_path}\n"
            f"Please place 'universal_credit_act_2025.pdf' in the data/ directory"
        )
    
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text


if __name__ == "__main__":
    # Test extraction
    pdf_path = "../data/universal_credit_act_2025.pdf"
    extracted_text = extract_text_from_pdf(pdf_path)
    print(f"Extracted {len(extracted_text)} characters")
