import os
import pdfplumber
from bs4 import BeautifulSoup

def read_file(filepath: str) -> str:
    """
    Reads content from a file, supporting .txt, .pdf, and .xml.

    Args:
        filepath (str): The path to the file.

    Returns:
        str: The extracted text content of the file.
    """
    _, extension = os.path.splitext(filepath.lower())
    content = ""

    if extension == '.pdf':
        with pdfplumber.open(filepath) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    content += page_text + "\n"
    elif extension == '.xml':
        with open(filepath, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f, 'xml')
            content = soup.get_text(separator="\n", strip=True)
    elif extension == '.txt':
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        raise ValueError(f"Unsupported file type: {extension}")

    return content

def write_file(filepath: str, content: str):
    """
    Writes content to a file.

    Args:
        filepath (str): The path to the output file.
        content (str): The content to write.
    """
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

