# PlagiarismGuard - AI Document Similarity and Plagiarism Detector

Compares two documents for both topical similarity and verbatim copied
passages, using a combination of TF-IDF cosine similarity and n-gram
shingle overlap so that both paraphrased and directly copied content get caught.

Tech Stack: Python, scikit-learn (TF-IDF), Flask, React.js

## Features
- Upload two documents (PDF, DOCX, or TXT) and get a combined similarity score
- TF-IDF cosine similarity captures overall topical and lexical overlap, including paraphrased content
- N-gram shingling (5-word and 8-word sequences) catches exact copied phrases even when surrounded by different filler text
- Surfaces the actual matching passages so a reviewer can see exactly what was copied
- Weighted combined score balances both signals rather than relying on either alone

## How It Works
1. Both documents are parsed to plain text depending on file type
2. `utils/similarity.py` computes two independent scores:
 - TF-IDF vectors for both documents, compared with cosine similarity
 - Word-level shingles (overlapping n-word sequences) compared using set intersection over union (Jaccard-style overlap)
3. The two scores are combined into a single similarity percentage, and the largest exact-match shingles are returned as evidence

## Getting Started

### Backend
```
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python app.py
```
Server runs on http://localhost:5000

### Frontend
```
cd frontend
npm install
npm run dev
```
App runs on http://localhost:5173

## API
| Method | Endpoint | Description |
|--------|-----------------|----------------------------------------------------------------------|
| POST | /api/compare | multipart form: document_a, document_b files -- returns similarity breakdown |
| GET | /api/health | Health check |

## Roadmap
- Support comparing one document against a corpus of many (batch mode)
- Sentence-level alignment view to highlight matches inline in both documents
- Citation-aware mode that excludes properly quoted/cited text from scoring

---
Built by Anusha V - https://www.linkedin.com/in/anushav20
