from docling.document_converter import DocumentConverter
import logging

logger = logging.getLogger(__name__)

def process_pdf(pdf_url: str):
    """Converts a remote PDF into clean, structured Markdown."""
    logger.info(f"Starting conversion for: {pdf_url}")
    
    converter = DocumentConverter()
    result = converter.convert(pdf_url)
    
    # We export to markdown because it preserves structural meaning 
    # better than plain text for LLMs.
    markdown_output = result.document.export_to_markdown()
    
    return markdown_output

if __name__ == "__main__":
    # Let's test it with a sample paper from ArXiv
    test_url = "https://arxiv.org/pdf/2401.10164.pdf" # A paper on RAG!
    content = process_pdf(test_url)
    
    print("\n--- Processed Markdown Snippet ---")
    print(content[:500]) # Print first 500 characters
