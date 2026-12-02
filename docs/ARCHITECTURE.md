# Architecture

This document explains how PlagiarismGuard is put together. The [README](../README.md) gives the overview.

## 1. Goals

- Catch both paraphrase and verbatim copying.
- Show evidence for any score.

## 2. Modules

```
plagiarismguard-detector/
├── backend/
│   ├── utils/
│   │   ├── parser.py             # PDF, DOCX and TXT to text
│   │   └── similarity.py         # TF-IDF cosine and shingle overlap
│   ├── app.py                    # Flask app and routes
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── App.jsx               # Upload and results UI
    │   ├── index.css
    │   └── main.jsx
    ├── index.html
    ├── package.json
    └── vite.config.js
```

## 3. Flow

```mermaid
flowchart LR
    A([Document A]) --> P[parser.py<br/>PDF / DOCX / TXT to text]
    B([Document B]) --> P
    P --> T[TF-IDF cosine similarity]
    P --> S[Word shingles<br/>set overlap]
    T --> C[Weighted combined score]
    S --> C
    S --> E[Largest exact-match shingles]
    C --> R([Similarity breakdown])
    E --> R
```

1. Both documents are parsed to plain text according to their file type.
2. `utils/similarity.py` computes TF-IDF vectors and their cosine similarity.
3. It also builds word-level shingles (overlapping n-word sequences) and compares them with set intersection over union.
4. The two scores are combined into one similarity percentage and the largest exact-match shingles are returned as evidence.

## 4. Design notes

- TF-IDF alone misses short copied passages inside long documents, which is why shingles are added.
- Shingle overlap alone misses paraphrase, which is why TF-IDF is kept.

## 5. Known limitations

- Compares two documents only.
- Lexical methods do not understand meaning; heavy paraphrase with different vocabulary can score low.
