"""
PlagiarismGuard - AI Document Similarity and Plagiarism Detector

Compares two documents using a combination of TF-IDF cosine similarity
(catches topical/paraphrased overlap) and n-gram shingle overlap (catches
verbatim copied phrases), and highlights the specific matching passages.
"""
import os
from flask import Flask, request, jsonify
from flask_cors import CORS

from utils.parser import extract_text
from utils.similarity import compare_documents

app = Flask(__name__)
CORS(app)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.config["MAX_CONTENT_LENGTH"] = 15 * 1024 * 1024


def _read_file(file_storage):
    filename = file_storage.filename
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if ext not in ("pdf", "docx", "txt"):
        raise ValueError(f"Unsupported file type for {filename}")
    path = os.path.join(UPLOAD_DIR, filename)
    file_storage.save(path)
    try:
        return extract_text(path, ext)
    finally:
        if os.path.exists(path):
            os.remove(path)


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


@app.route("/api/compare", methods=["POST"])
def compare():
    if "document_a" not in request.files or "document_b" not in request.files:
        return jsonify({"error": "Both document_a and document_b files are required"}), 400

    try:
        text_a = _read_file(request.files["document_a"])
        text_b = _read_file(request.files["document_b"])
        if not text_a.strip() or not text_b.strip():
            return jsonify({"error": "One or both documents contained no extractable text"}), 400

        result = compare_documents(text_a, text_b)
        return jsonify(result)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
