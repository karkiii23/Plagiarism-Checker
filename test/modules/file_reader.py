"""
file_reader.py

Supports:
- PDF (.pdf)
- Word (.docx)
- Text (.txt)
- CSV (.csv)
- Excel (.xlsx, .xls)
- PowerPoint (.pptx)
- HTML (.html)

Usage:
    from modules.file_reader import read_file

    text = read_file("sample.pdf")
"""

import os
import pdfplumber
import pandas as pd
from docx import Document
from pptx import Presentation
from bs4 import BeautifulSoup


# -------------------------------------------------------
# PDF Reader
# -------------------------------------------------------

def read_pdf(file_path):
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


# -------------------------------------------------------
# DOCX Reader
# -------------------------------------------------------

def read_docx(file_path):
    doc = Document(file_path)

    text = []

    for para in doc.paragraphs:
        text.append(para.text)

    return "\n".join(text)


# -------------------------------------------------------
# TXT Reader
# -------------------------------------------------------

def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


# -------------------------------------------------------
# CSV Reader
# -------------------------------------------------------

def read_csv(file_path):
    df = pd.read_csv(file_path)

    return df.to_string(index=False)


# -------------------------------------------------------
# Excel Reader
# -------------------------------------------------------

def read_excel(file_path):

    excel = pd.ExcelFile(file_path)

    all_text = []

    for sheet in excel.sheet_names:

        df = pd.read_excel(file_path, sheet_name=sheet)

        all_text.append(f"\n===== Sheet: {sheet} =====\n")
        all_text.append(df.to_string(index=False))

    return "\n".join(all_text)


# -------------------------------------------------------
# PowerPoint Reader
# -------------------------------------------------------

def read_pptx(file_path):

    prs = Presentation(file_path)

    text = []

    for slide in prs.slides:

        for shape in slide.shapes:

            if hasattr(shape, "text"):
                text.append(shape.text)

    return "\n".join(text)


# -------------------------------------------------------
# HTML Reader
# -------------------------------------------------------

def read_html(file_path):

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:

        soup = BeautifulSoup(f, "html.parser")

    return soup.get_text(separator=" ")


# -------------------------------------------------------
# Main Reader Function
# -------------------------------------------------------

def read_file(file_path):
    """
    Automatically detects file extension
    and returns extracted text.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} not found.")

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return read_pdf(file_path)

    elif extension == ".docx":
        return read_docx(file_path)

    elif extension == ".txt":
        return read_txt(file_path)

    elif extension == ".csv":
        return read_csv(file_path)

    elif extension in [".xlsx", ".xls"]:
        return read_excel(file_path)

    elif extension == ".pptx":
        return read_pptx(file_path)

    elif extension == ".html":
        return read_html(file_path)

    else:
        raise ValueError(f"Unsupported file type: {extension}")