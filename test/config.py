import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

REPORT_FOLDER = os.path.join(BASE_DIR, "reports")

ALLOWED_EXTENSIONS = {
    "pdf",
    "docx",
    "txt",
    "csv",
    "xlsx",
    "xls",
    "pptx",
    "html"
}