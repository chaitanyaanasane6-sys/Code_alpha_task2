"""
app.py
======
Flask backend for the Sant Gadge Baba University FAQ chatbot (Task 2).

Endpoints
---------
GET  /                  -> service health + FAQ count
GET  /api/faqs          -> full FAQ list
GET  /api/quick-replies -> one representative question per category
POST /api/chat          -> { "message": "..." } -> best answer + confidence

Run locally:
    cd backend
    pip install -r requirements.txt
    python app.py            # starts on http://localhost:5000
"""

from flask import Flask, request, jsonify
from flask_cors import CORS

from faq_matcher import FAQMatcher

app = Flask(__name__)
CORS(app)  # allow the Next.js frontend (different origin) to call this API

matcher = FAQMatcher()


@app.route("/")
def index():
    return jsonify({
        "service": "Sant Gadge Baba University FAQ Chatbot",
        "status": "running",
        "faq_count": len(matcher.faqs),
        "categories": matcher.meta.get("categories", []),
        "threshold": matcher.threshold,
        "endpoints": ["/api/faqs", "/api/quick-replies", "/api/chat"],
    })


@app.route("/api/faqs", methods=["GET"])
def get_faqs():
    return jsonify({
        "university": matcher.meta.get("university"),
        "faq_count": len(matcher.faqs),
        "faqs": matcher.faqs,
    })


@app.route("/api/quick-replies", methods=["GET"])
def quick_replies():
    return jsonify({"quick_replies": matcher.get_quick_replies()})


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True, silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Empty message", "matched": False}), 400

    result = matcher.match(message)
    return jsonify({
        "query": message,
        "response": result,
    })


if __name__ == "__main__":
    print(f"[FAQ Chatbot] loaded {len(matcher.faqs)} FAQs | threshold={matcher.threshold}")
    app.run(host="0.0.0.0", port=5000, debug=True)
