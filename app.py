
from flask import Flask, render_template, request, jsonify
from nlp_utils import FAQMatcher

app = Flask(__name__)

# Build FAQ matcher once when the application starts
print("Loading FAQ dataset and building TF-IDF matrix...")

matcher = FAQMatcher()

print(f"Ready — {len(matcher.faqs)} FAQs loaded.\n")


# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Get FAQ questions
@app.route("/api/faqs", methods=["GET"])
def get_faqs():
    return jsonify({
        "questions": matcher.all_questions(),
        "count": len(matcher.faqs)
    })


# Chat API
@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}
    query = (data.get("query") or "").strip()

    if not query:
        return jsonify({
            "found": False,
            "answer": "Please enter a question first.",
            "matched_question": "",
            "confidence": 0.0,
            "suggestions": matcher.all_questions()[:4]
        }), 400

    result = matcher.match(query)

    return jsonify(result)


# Health check
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "faqs_loaded": len(matcher.faqs)
    })


# Run application
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
