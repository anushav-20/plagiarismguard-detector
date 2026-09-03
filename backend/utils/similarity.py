"""
Document similarity detection combining two complementary signals:
1. TF-IDF cosine similarity -- catches overall topical/lexical overlap
2. N-gram (shingling) overlap -- catches copy-pasted phrases even if
   surrounded by different filler text, which pure TF-IDF can miss
"""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def _normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def _shingles(text: str, n: int = 5) -> set:
    words = text.split()
    return {" ".join(words[i:i + n]) for i in range(len(words) - n + 1)}


def shingle_overlap(text_a: str, text_b: str, n: int = 5) -> float:
    a, b = _shingles(_normalize(text_a), n), _shingles(_normalize(text_b), n)
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def find_matching_passages(text_a: str, text_b: str, n: int = 8) -> list[str]:
    """Returns exact n-gram shingles shared between both documents --
    a proxy for directly copied phrases."""
    a, b = _shingles(_normalize(text_a), n), _shingles(_normalize(text_b), n)
    return sorted(a & b, key=len, reverse=True)[:10]


def tfidf_similarity(text_a: str, text_b: str) -> float:
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf = vectorizer.fit_transform([text_a, text_b])
    return float(cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0])


def compare_documents(text_a: str, text_b: str) -> dict:
    tfidf_score = tfidf_similarity(text_a, text_b)
    shingle_score = shingle_overlap(text_a, text_b)
    matching_passages = find_matching_passages(text_a, text_b)

    # Weighted combination: shingle overlap catches verbatim copying,
    # TF-IDF catches paraphrased/reordered similarity
    combined_score = round((tfidf_score * 0.5 + shingle_score * 0.5) * 100, 1)

    if combined_score >= 70:
        verdict = "High similarity -- likely substantial copying"
    elif combined_score >= 35:
        verdict = "Moderate similarity -- some shared content or paraphrasing"
    else:
        verdict = "Low similarity -- documents appear largely original relative to each other"

    return {
        "combined_similarity_pct": combined_score,
        "tfidf_similarity_pct": round(tfidf_score * 100, 1),
        "exact_phrase_overlap_pct": round(shingle_score * 100, 1),
        "matching_passages": matching_passages,
        "verdict": verdict,
    }
