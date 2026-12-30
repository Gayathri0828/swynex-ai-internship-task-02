
import csv
from pathlib import Path

from knowledge_assistant import KnowledgeAssistant

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

assistant = KnowledgeAssistant()

tests = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "question": "How do I reset access?",
        "expected": "Retrieve password reset reference answer",
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "question": "",
        "expected": "Reject empty question",
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "question": "What is the weather on Mars?",
        "expected": "Abstain when no relevant evidence exists",
    },
]

results = []

for test in tests:
    observed_result = assistant.retrieve(test["question"])

    if test["test_id"] == "T01":
        passed = (
            observed_result["status"] == "success"
            and observed_result["answer"]
            == "Use account settings to request a reset."
            and observed_result["evidence"]["case_id"] == "CASE-0001"
        )
        observed = (
            f"Retrieved answer: {observed_result.get('answer')}"
        )
        evidence = (
            f"Retrieved record: "
            f"{observed_result.get('evidence', {}).get('case_id')}"
        )

    elif test["test_id"] == "T02":
        passed = observed_result["status"] == "rejected"
        observed = observed_result["message"]
        evidence = "Empty input rejection verified."

    else:
        passed = observed_result["status"] == "abstain"
        observed = observed_result["message"]
        evidence = (
            f"No evidence returned; similarity: "
            f"{observed_result.get('similarity')}"
        )

    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": test["expected"],
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": evidence,
    })

output_file = OUTPUT_DIR / "validation-results.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("\nVALIDATION SUMMARY")
print("------------------")

for result in results:
    print(result["test_id"], result["pass_fail"], result["observed"])

passed_count = sum(r["pass_fail"] == "PASS" for r in results)
failed_count = len(results) - passed_count

print("\nTotal:", len(results))
print("Passed:", passed_count)
print("Failed:", failed_count)
print("\nSaved:", output_file)
