
import csv
import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "input" / "practice-data.csv"

# Retrieval settings
MIN_SIMILARITY = 0.30

ALLOWED_ACTIONS = {
    "answer",
    "route to support",
    "abstain"
}


class KnowledgeAssistant:

    def __init__(self):
        self.records = []
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            strip_accents="unicode"
        )
        self.question_vectors = None

        self.load_knowledge_base()

    def normalize(self, text):
        text = str(text).lower().strip()
        text = re.sub(r"[^a-z0-9\s]", " ", text)
        return re.sub(r"\s+", " ", text)

    def load_knowledge_base(self):
        if not DATA_FILE.exists():
            raise FileNotFoundError(
                f"Knowledge base not found: {DATA_FILE}"
            )

        required_columns = {
            "case_id",
            "intent",
            "question",
            "reference_answer",
            "expected_action"
        }

        with open(DATA_FILE, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            if not required_columns.issubset(reader.fieldnames or []):
                raise ValueError("Knowledge base has missing columns.")

            for row in reader:
                if not all(row.get(field, "").strip()
                           for field in required_columns):
                    continue

                if row["expected_action"].strip().lower() not in ALLOWED_ACTIONS:
                    continue

                self.records.append(row)

        if not self.records:
            raise ValueError("No valid knowledge-base records found.")

        questions = [
            self.normalize(record["question"])
            for record in self.records
        ]

        self.question_vectors = self.vectorizer.fit_transform(questions)

        print(f"Knowledge base loaded: {len(self.records)} records")

    def retrieve(self, user_question):
        if not user_question or not user_question.strip():
            return {
                "status": "rejected",
                "message": "Please enter a question.",
                "evidence": None
            }

        clean_question = self.normalize(user_question)

        if not clean_question:
            return {
                "status": "rejected",
                "message": "Question does not contain valid text.",
                "evidence": None
            }

        query_vector = self.vectorizer.transform([clean_question])

        scores = cosine_similarity(
            query_vector,
            self.question_vectors
        )[0]

        best_index = scores.argmax()
        best_score = float(scores[best_index])
        best_record = self.records[best_index]

        if best_score < MIN_SIMILARITY:
            return {
                "status": "abstain",
                "message": "No sufficiently relevant verified answer was found.",
                "similarity": round(best_score, 3),
                "evidence": None
            }

        return {
            "status": "success",
            "intent": best_record["intent"],
            "action": best_record["expected_action"],
            "answer": best_record["reference_answer"],
            "similarity": round(best_score, 3),
            "evidence": {
                "case_id": best_record["case_id"],
                "reference_question": best_record["question"]
            }
        }

    def ask(self, user_question):
        result = self.retrieve(user_question)

        if result["status"] == "rejected":
            print("\nAssistant:", result["message"])
            return result

        if result["status"] == "abstain":
            print("\nAssistant:", result["message"])
            print("Similarity:", result["similarity"])
            return result

        print("\nAssistant:", result["answer"])
        print("Intent:", result["intent"])
        print("Action:", result["action"])
        print("Similarity:", result["similarity"])
        print("Evidence:", result["evidence"]["case_id"])

        return result


def main():
    assistant = KnowledgeAssistant()

    print("\n===================================")
    print("   SUPPORT KNOWLEDGE ASSISTANT")
    print("===================================")
    print("Enter a question or type 'exit' to stop.")

    while True:
        question = input("\nYou: ")

        if question.strip().lower() == "exit":
            print("Assistant: Goodbye!")
            break

        assistant.ask(question)


if __name__ == "__main__":
    main()
