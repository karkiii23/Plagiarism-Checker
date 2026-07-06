import os
import gradio as gr
import pandas as pd

# -------------------------------
# Import Your Modules
# -------------------------------

from modules.file_reader import read_file
from modules.preprocessing import TextPreprocessor
from modules.tfidf_similarity import TFIDFSimilarity
from modules.ngram_similarity import NGramSimilarity
from modules.sequence_similarity import SequenceSimilarity
from modules.sbert_similarity import SBERTSimilarity
from modules.weighted_similarity import WeightedSimilarity
from modules.sentence_matcher import SentenceMatcher
from modules.visualization import Visualization
from modules.pdf_report import PDFReport

# -------------------------------
# Create Required Folders
# -------------------------------

os.makedirs("uploads", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("static/images", exist_ok=True)

# -------------------------------
# Initialize Modules
# -------------------------------

preprocessor = TextPreprocessor()

tfidf_model = TFIDFSimilarity()

ngram_model = NGramSimilarity()

sequence_model = SequenceSimilarity()

sbert_model = SBERTSimilarity()

weighted_model = WeightedSimilarity()

sentence_matcher = SentenceMatcher()

visual = Visualization()

pdf = PDFReport()

# --------------------------------------------------------
# Theme
# --------------------------------------------------------
# A richer, branded theme instead of the Gradio default.
# Swap the hues/font below to restyle the whole app in one place.

theme = gr.themes.Soft(
    primary_hue=gr.themes.colors.indigo,
    secondary_hue=gr.themes.colors.violet,
    neutral_hue=gr.themes.colors.slate,
    font=[gr.themes.GoogleFont("Inter"), "ui-sans-serif", "system-ui", "sans-serif"],
    font_mono=[gr.themes.GoogleFont("JetBrains Mono"), "ui-monospace", "monospace"],
).set(
    body_background_fill="*neutral_50",
    body_background_fill_dark="*neutral_950",
    button_primary_background_fill="linear-gradient(90deg, *primary_500, *secondary_500)",
    button_primary_background_fill_hover="linear-gradient(90deg, *primary_600, *secondary_600)",
    button_primary_text_color="white",
    block_radius="16px",
    block_shadow="0 2px 10px rgba(0,0,0,0.06)",
)

# -------------------------------
# Custom CSS: navigation bar + polish
# -------------------------------

custom_css = """
#nav-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 14px 28px;
    margin: -20px -20px 20px -20px;
    background: linear-gradient(90deg, #4338ca 0%, #7c3aed 100%);
    border-radius: 0 0 18px 18px;
    box-shadow: 0 4px 16px rgba(67, 56, 202, 0.25);
}
#nav-brand {
    display: flex;
    align-items: center;
    gap: 10px;
}
#nav-brand .logo {
    font-size: 26px;
}
#nav-brand .title {
    color: #ffffff;
    font-size: 20px;
    font-weight: 700;
    letter-spacing: 0.2px;
}
#nav-brand .subtitle {
    color: #e0e7ff;
    font-size: 12px;
    font-weight: 400;
}
#nav-links {
    display: flex;
    gap: 22px;
}
#nav-links a {
    color: #ede9fe;
    text-decoration: none;
    font-size: 14px;
    font-weight: 500;
    opacity: 0.9;
    transition: opacity 0.2s ease;
}
#nav-links a:hover {
    opacity: 1;
    text-decoration: underline;
}
#nav-badge {
    background: rgba(255,255,255,0.18);
    color: white;
    padding: 4px 12px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 600;
}
"""

# --------------------------------------------------------
# Main Processing Function
# --------------------------------------------------------

def check_plagiarism(files):

    if files is None:

        return (
            None,
            None,
            None,
            None,
            "Please upload at least two files.",
            None,
            None,
            None
        )

    if len(files) < 2:

        return (
            None,
            None,
            None,
            None,
            "Please upload at least two files.",
            None,
            None,
            None
        )

    documents = []

    filenames = []

    # ---------------------------------------
    # Read Files
    # ---------------------------------------

    for file in files:

        filepath = file.name

        filenames.append(
            os.path.basename(filepath)
        )

        text = read_file(filepath)

        processed = preprocessor.preprocess(text)

        documents.append(
            processed["clean_text"]
        )

    # ---------------------------------------
    # Similarity Algorithms
    # ---------------------------------------

    tfidf_matrix = tfidf_model.compute(
        documents
    )

    ngram_matrix = ngram_model.compute(
        documents
    )

    sequence_matrix = sequence_model.compute(
        documents
    )

    sbert_matrix = sbert_model.compute(
        documents
    )

    final_similarity = weighted_model.calculate(

        tfidf_matrix,

        ngram_matrix,

        sequence_matrix,

        sbert_matrix

    )

    # ---------------------------------------
    # Visualization
    # ---------------------------------------

    heatmap = visual.heatmap(

        final_similarity,

        filenames

    )

    similarity_table = visual.similarity_table(

        final_similarity,

        filenames

    )

    # ---------------------------------------
    # Pair Labels
    # ---------------------------------------

    pair_labels = []

    pair_scores = []

    for i in range(len(filenames)):

        for j in range(i + 1, len(filenames)):

            pair_labels.append(

                f"{filenames[i]} vs {filenames[j]}"

            )

            pair_scores.append(

                round(

                    final_similarity[i][j] * 100,

                    2

                )

            )

    chart = visual.similarity_chart(

        pair_labels,

        pair_scores

    )

    # ---------------------------------------
    # Sentence Matching
    # ---------------------------------------

    all_matches = []

    for i in range(len(documents)):

        for j in range(i + 1, len(documents)):

            matches = sentence_matcher.compare(
                documents[i],
                documents[j]
            )

            for match in matches:

                match["document1"] = filenames[i]

                match["document2"] = filenames[j]

                all_matches.append(match)

    # ---------------------------------------
    # Statistics
    # ---------------------------------------

    highest_similarity = round(
        final_similarity.max() * 100,
        2
    )

    average_similarity = round(
        final_similarity.mean() * 100,
        2
    )

    total_documents = len(documents)

    total_matches = len(all_matches)

    # ---------------------------------------
    # Save CSV
    # ---------------------------------------

    csv_path = "reports/similarity.csv"

    similarity_table.to_csv(csv_path)

    # ---------------------------------------
    # Save Excel
    # ---------------------------------------

    excel_path = "reports/similarity.xlsx"

    similarity_table.to_excel(excel_path)

    # ---------------------------------------
    # PDF Report
    # ---------------------------------------

    pdf_path = pdf.generate(
        similarity_table,
        heatmap,
        "reports/Plagiarism_Report.pdf"
    )

    # ---------------------------------------
    # Match DataFrame
    # ---------------------------------------

    if len(all_matches) == 0:

        match_df = pd.DataFrame(
            columns=[
                "Document 1",
                "Document 2",
                "Sentence 1",
                "Sentence 2",
                "Similarity"
            ]
        )

    else:

        match_df = pd.DataFrame(all_matches)

    # ---------------------------------------
    # Summary
    # ---------------------------------------

    summary = f"""
Total Documents : {total_documents}
Highest Similarity : {highest_similarity:.2f} %
Average Similarity : {average_similarity:.2f} %
Matching Sentences : {total_matches}
PDF Report : Generated Successfully
"""

    return (

        similarity_table,

        heatmap,

        chart,

        match_df,

        summary,

        pdf_path,

        csv_path,

        excel_path

    )


# --------------------------------------------------------
# Gradio Interface
# --------------------------------------------------------

with gr.Blocks(title="Advanced Plagiarism Checker", theme=theme, css=custom_css) as demo:

    # ---------------- Navigation Bar ----------------
    gr.HTML(
        """
        <div id="nav-bar">
            <div id="nav-brand">
                <span class="logo">📄</span>
                <div>
                    <div class="title">Advanced Plagiarism Checker</div>
                    <div class="subtitle">TF-IDF · N-Gram · Sequence · SBERT similarity engine</div>
                </div>
            </div>
            <div id="nav-links">
                <a href="#upload-section">Upload</a>
                <a href="#results-section">Results</a>
                <a href="#reports-section">Reports</a>
                <span id="nav-badge">v1.0</span>
            </div>
        </div>
        """
    )

    gr.Markdown(
        "Upload two or more documents to compare plagiarism."
    )

    with gr.Group(elem_id="upload-section"):

        files = gr.File(

            file_count="multiple",

            label="Upload Documents"

        )

        check = gr.Button(

            "Check Plagiarism",

            variant="primary"

        )

    with gr.Group(elem_id="results-section"):

        output_table = gr.Dataframe(

            label="Similarity Matrix"

        )

        with gr.Row():

            output_heatmap = gr.Image(

                label="Heatmap"

            )

            output_chart = gr.Image(

                label="Pairwise Similarity Chart"

            )

        output_matches = gr.Dataframe(

            label="Matching Sentences"

        )

        status = gr.Textbox(

            label="Summary"

        )

    with gr.Group(elem_id="reports-section"):

        with gr.Row():

            output_pdf = gr.DownloadButton(
                label="📄 Download PDF Report",
                value="reports/Plagiarism_Report.pdf"
            )

            output_csv = gr.DownloadButton(
                label="📊 Download CSV",
                value="reports/similarity.csv"
            )

            output_excel = gr.DownloadButton(
                label="📈 Download Excel",
                value="reports/similarity.xlsx"
            )

    check.click(

        fn=check_plagiarism,

        inputs=files,

        outputs=[

            output_table,

            output_heatmap,

            output_chart,

            output_matches,

            status,

            output_pdf,

            output_csv,

            output_excel

        ]

    )

demo.launch()