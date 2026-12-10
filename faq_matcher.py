
import json
import re
import string
from pathlib import Path

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_THRESHOLD = 0.20  
SYNONYMS = {
    "examination": "exam",
    "examinations": "exam",
    "exams": "exam",
    "tuitions": "tuition",
    "scholarships": "scholarship",
    "accommodation": "hostel",
    "accommodations": "hostel",
}


_NLTK_RESOURCES = [
    ("punkt", "tokenizers/punkt"),
    ("punkt_tab", "tokenizers/punkt_tab"),
    ("stopwords", "corpora/stopwords"),
    ("wordnet", "corpora/wordnet"),
    ("omw-1.4", "corpora/omw-1.4"),
]

def _ensure_nltk():
    for resource, data_path in _NLTK_RESOURCES:
        try:
            nltk.data.find(data_path)
        except LookupError:
            nltk.download(resource, quiet=True)

_ensure_nltk()


class FAQMatcher:
    """Loads FAQs, preprocesses text, and ranks FAQs by TF-IDF cosine similarity."""

    def __init__(self, faq_path=None, threshold=DEFAULT_THRESHOLD):
        if faq_path is None:
            faq_path = BASE_DIR / "faqs.json"
        with open(faq_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.meta = {k: v for k, v in data.items() if k != "faqs"}
        self.faqs = data["faqs"]
        self.threshold = threshold

        self.stop_words = set(stopwords.words("english"))
        self.lemmatizer = WordNetLemmatizer()
        self.punct_table = str.maketrans("", "", string.punctuation)

       
        processed_questions = [self._preprocess(f["question"]) for f in self.faqs]
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
        self.tfidf_matrix = self.vectorizer.fit_transform(processed_questions)

    def _preprocess(self, text):
        text = text.lower()
        tokens = word_tokenize(text)
        tokens = [t.translate(self.punct_table) for t in tokens]
        tokens = [t for t in tokens if t and t not in self.stop_words and len(t) > 1]
        tokens = [self.lemmatizer.lemmatize(t) for t in tokens]
        tokens = [SYNONYMS.get(t, t) for t in tokens]
        return " ".join(tokens)

    
    def _rank(self, query, top_k=3):
        processed = self._preprocess(query)
        if not processed.strip():
            return []
        query_vec = self.vectorizer.transform([processed])
        scores = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        results = []
        for i in ranked[:top_k]:
            results.append({
                "id": self.faqs[i]["id"],
                "category": self.faqs[i]["category"],
                "question": self.faqs[i]["question"],
                "answer": self.faqs[i]["answer"],
                "confidence": round(float(scores[i]), 4),
            })
        return results

    def match(self, query, top_k=3):
        """Return the best FAQ answer or a fallback when confidence is too low."""
        results = self._rank(query, top_k=top_k)
        best = results[0] if results else None
        confidence = best["confidence"] if best else 0.0

        if best is None or confidence < self.threshold:
            return {
                "matched": False,
                "query": query,
                "answer": (
                    "I'm sorry, I couldn't find a confident answer to that. "
                    "Could you rephrase your question, or try one of the suggested "
                    "topics below. You can also contact the helpdesk directly at "
                    "helpdesk@santgadgebabauniversity.edu or +91-XXXX-XXX-XXX."
                ),
                "confidence": confidence,
                "suggestions": self.get_quick_replies(),
                "top_results": results,
            }

        return {
            "matched": True,
            "query": query,
            "answer": best["answer"],
            "question": best["question"],
            "category": best["category"],
            "confidence": confidence,
            "suggestions": self._related_questions(best, results),
            "top_results": results,
        }

    def get_quick_replies(self):
        """One representative question per category -> initial quick replies."""
        seen = set()
        out = []
        for f in self.faqs:
            if f["category"] not in seen:
                seen.add(f["category"])
                out.append(f["question"])
        return out

    def _related_questions(self, best, results):
        """Suggest other matched questions (excluding the one we answered)."""
        return [r["question"] for r in results if r["id"] != best["id"]][:4]
    
if __name__ == "__main__":
    import sys
    matcher = FAQMatcher()
    q = " ".join(sys.argv[1:]) or "how do I apply for admission"
    print(json.dumps(matcher.match(q), indent=2))
