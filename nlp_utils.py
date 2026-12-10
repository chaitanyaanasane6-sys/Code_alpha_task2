
import json
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class FAQMatcher:

    def __init__(self, faq_file="faqs.json"):

        path = os.path.join(os.path.dirname(__file__), faq_file)

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Convert different FAQ formats into a standard format
        if isinstance(data, dict):
            data = data.get("faqs", data)

        self.faqs = []

        if isinstance(data, dict):
            for question, answer in data.items():
                if isinstance(answer, str):
                    self.faqs.append({
                        "question": str(question),
                        "answer": answer
                    })

        elif isinstance(data, list):
            for item in data:
                if isinstance(item, dict):
                    question = item.get("question")
                    answer = item.get("answer")

                    if question and answer:
                        self.faqs.append({
                            "question": str(question),
                            "answer": str(answer)
                        })

                elif isinstance(item, str):
                    self.faqs.append({
                        "question": item,
                        "answer": "Please contact your college administration for more information."
                    })

        if not self.faqs:
            raise ValueError("No valid FAQs found in faqs.json")

        self.questions = [
            item.get("question", "") for item in self.faqs
        ]

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2)
        )

        self.question_vectors = self.vectorizer.fit_transform(
            self.questions
        )

    def all_questions(self):
        return self.questions

    def match(self, query):

        query_vector = self.vectorizer.transform([query])

        similarities = cosine_similarity(
            query_vector,
            self.question_vectors
        )[0]

        best_index = similarities.argmax()
        confidence = float(similarities[best_index])

        if confidence < 0.15:
            return {
                "found": False,
                "answer": "Sorry, I could not understand your question. Please try again.",
                "matched_question": "",
                "confidence": round(confidence, 2),
                "suggestions": self.questions[:4]
            }

        matched_faq = self.faqs[best_index]

        return {
            "found": True,
            "answer": matched_faq["answer"],
            "matched_question": matched_faq["question"],
            "confidence": round(confidence, 2),
            "suggestions": [
                q for i, q in enumerate(self.questions)
                if i != best_index
            ][:4]
        }
