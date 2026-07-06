# 📄 Advanced AI Plagiarism Checker

An AI-powered plagiarism detection system built using **Python** and **Gradio**. The application compares documents using multiple similarity algorithms and generates a plagiarism report with visualizations.

---

## 🚀 Features

- 📄 Upload PDF, DOCX, TXT, CSV, PPTX, XLSX, and HTML files
- 🔍 TF-IDF + Cosine Similarity
- 🧠 SBERT Semantic Similarity
- 🔠 N-Gram Similarity
- 📝 Sequence Matching
- ⚖️ Weighted Final Similarity Score
- 📌 Sentence-Level Matching
- 📊 Heatmap Visualization
- 📈 Pairwise Similarity Chart
- 📑 PDF Report Generation
- 🌐 Interactive Gradio Web Interface

---

## 🛠️ Tech Stack

- Python
- Gradio
- Scikit-learn
- Sentence Transformers (SBERT)
- NLTK
- NumPy
- Pandas
- Matplotlib
- ReportLab
- PyPDF2
- pdfplumber

---

## 📂 Project Structure

```
Advanced-Plagiarism-Checker/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
│
├── modules/
│   ├── file_reader.py
│   ├── preprocessing.py
│   ├── tfidf_similarity.py
│   ├── ngram_similarity.py
│   ├── sequence_similarity.py
│   ├── sbert_similarity.py
│   ├── weighted_similarity.py
│   ├── sentence_matcher.py
│   ├── visualization.py
│   ├── pdf_report.py
│   └── helper.py
│
├── uploads/
├── reports/
├── static/
└── data/
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/karkiii23/Plagiarism-Checker.git
cd Plagiarism-Checker
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python app.py
```

The Gradio interface will open in your browser.

---

## 📸 Screenshots

Add screenshots here after uploading the project.

- Home Page
- File Upload Interface
- Similarity Result
- Heatmap
- PDF Report

---

## 📊 Similarity Algorithms

| Algorithm | Purpose |
|-----------|----------|
| TF-IDF + Cosine Similarity | Lexical similarity |
| SBERT | Semantic similarity |
| N-Gram | Phrase matching |
| Sequence Matcher | Character-level similarity |
| Weighted Score | Final plagiarism percentage |

---

## 📈 Future Enhancements

- OCR Support for Scanned PDFs
- AI Rewrite Detection
- Multi-file Comparison
- Cloud Storage Integration
- Hugging Face Spaces Deployment
- Docker Support

---

## 👨‍💻 Author

**Shubham Singh Karki**

- GitHub: https://github.com/karkiii23
- LinkedIn: https://linkedin.com/in/shubham-singh-karki

---

## 📜 License

This project is licensed under the MIT License.

---

## ⭐ If you found this project useful, consider giving it a star on GitHub!
