import React, { useState } from "react";
import axios from "axios";

const API = "http://localhost:5000/api";

export default function App() {
  const [docA, setDocA] = useState(null);
  const [docB, setDocB] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const compare = async () => {
    if (!docA || !docB) {
      setError("Upload both documents to compare.");
      return;
    }
    setError("");
    setLoading(true);
    const formData = new FormData();
    formData.append("document_a", docA);
    formData.append("document_b", docB);

    try {
      const res = await axios.post(`${API}/compare`, formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setResult(res.data);
    } catch (e) {
      setError(e.response?.data?.error || "Something went wrong.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header>
        <h1>PlagiarismGuard</h1>
        <p>Compare two documents for topical similarity and copied passages</p>
      </header>

      <div className="upload-row">
        <div className="upload-box">
          <label>Document A</label>
          <input type="file" accept=".pdf,.docx,.txt" onChange={(e) => setDocA(e.target.files[0])} />
        </div>
        <div className="upload-box">
          <label>Document B</label>
          <input type="file" accept=".pdf,.docx,.txt" onChange={(e) => setDocB(e.target.files[0])} />
        </div>
      </div>

      {error && <p className="error">{error}</p>}
      <button onClick={compare} disabled={loading}>{loading ? "Comparing..." : "Compare Documents"}</button>

      {result && (
        <div className="result">
          <div className="score-card">
            <span className="score">{result.combined_similarity_pct}%</span>
            <p>{result.verdict}</p>
          </div>
          <div className="breakdown">
            <div><span>Topical Similarity (TF-IDF)</span><strong>{result.tfidf_similarity_pct}%</strong></div>
            <div><span>Exact Phrase Overlap</span><strong>{result.exact_phrase_overlap_pct}%</strong></div>
          </div>
          {result.matching_passages.length > 0 && (
            <div className="passages">
              <h3>Matching Passages</h3>
              {result.matching_passages.map((p, i) => <p key={i} className="passage">{p}</p>)}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
