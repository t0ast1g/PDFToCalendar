"""
PDF Extractor Module
Extracts text content from PDF files for calendar processing.
"""
import pdfplumber
from typing import Optional


class PDFExtractor:
    """Handles extraction of text from PDF files."""
    
    def __init__(self, pdf_path: str):
        """
        Initialize the PDF extractor.
        
        Args:
            pdf_path: Path to the PDF file to extract from
        """
        self.pdf_path = pdf_path
    
    def extract_text(self) -> str:
        """
        Extract all text from the PDF file.
        
        Returns:
            Extracted text as a single string
            
        Raises:
            FileNotFoundError: If PDF file doesn't exist
            Exception: If PDF extraction fails
        """
        try:
            text_content = []
            
            with pdfplumber.open(self.pdf_path) as pdf:
                print(f"Processing PDF: {self.pdf_path}")
                print(f"Total pages: {len(pdf.pages)}")
                
                for page_num, page in enumerate(pdf.pages, 1):
                    print(f"Extracting page {page_num}...")
                    page_text = page.extract_text()
                    
                    if page_text:
                        text_content.append(f"\n--- Page {page_num} ---\n")
                        text_content.append(page_text)
            
            full_text = "\n".join(text_content)
            
            if not full_text.strip():
                raise Exception("No text could be extracted from the PDF")
            
            print(f"Successfully extracted {len(full_text)} characters")
            return full_text
            
        except FileNotFoundError:
            raise FileNotFoundError(f"PDF file not found: {self.pdf_path}")
        except Exception as e:
            raise Exception(f"Failed to extract text from PDF: {str(e)}")
    
    def extract_text_by_page(self) -> list[str]:
        """
        Extract text from PDF, returning a list of text per page.
        
        Returns:
            List of strings, one per page
        """
        try:
            page_texts = []
            
            with pdfplumber.open(self.pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        page_texts.append(page_text)
            
            return page_texts
            
        except Exception as e:
            raise Exception(f"Failed to extract text by page: {str(e)}")

