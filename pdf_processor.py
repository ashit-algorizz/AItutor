"""
PDF Processing module for AI Teaching Assistant
Handles text extraction from PDF files
"""
import PyPDF2


def extract_text_from_pdf(pdf_file):
    """
    Extract text content from a PDF file
    
    Args:
        pdf_file: File object or file-like object containing PDF data
        
    Returns:
        str: Extracted text from all pages, or error message if extraction fails
    """
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error extracting text: {str(e)}"
