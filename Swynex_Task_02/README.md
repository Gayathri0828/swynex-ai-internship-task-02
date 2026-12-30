# Swynex Technologies – AI Internship
## Task 02: Integrate Model with Knowledge Base

### 1. Project Overview

The Support Knowledge Assistant is a Python-based application developed as part of the Swynex Technologies AI Internship – Task 02.

The application retrieves relevant information from a predefined knowledge base and provides verified reference answers to user questions.

It uses TF-IDF vectorization and cosine similarity to identify relevant knowledge-base records and avoids providing unsupported answers when no sufficiently relevant information is found.

### 2. Objectives

- Integrate a retrieval component with a structured knowledge base.
- Retrieve relevant reference answers based on user questions.
- Identify the corresponding support intent and expected action.
- Provide evidence from the retrieved knowledge-base record.
- Abstain when no sufficiently relevant verified answer is available.
- Validate normal, empty and unsupported user inputs.

### 3. Technologies Used

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Machine Learning Library:** Scikit-learn
- **Text Processing:** TF-IDF Vectorization
- **Similarity Measurement:** Cosine Similarity
- **Data Handling:** CSV and JSON
- **Development Environment:** Visual Studio Code

### 4. Project Structure

```text
Swynex_Task_02/
│
├── evidence/
│   ├── 01_application.png
│   ├── 02_password_reset.png
│   ├── 03_billing.png
│   ├── 04_abstain.png
│   └── 05_validation.png
│
├── input/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   ├── mock-input.json
│   └── validation-template.csv
│
├── output/
│   ├── validation-results.csv
│   └── validation-template-completed.csv
│
├── src/
│   ├── app.py
│   ├── knowledge_assistant.py
│   └── validate_assistant.py
│
└── README.md
```

### 5. Working Process

1. Load the fictional practice records from the CSV knowledge base.
2. Validate the required columns and knowledge-base records.
3. Preprocess the questions using text normalization.
4. Convert knowledge-base questions into TF-IDF vectors.
5. Convert the user's question into a TF-IDF vector.
6. Calculate cosine similarity to identify the most relevant record.
7. Compare the similarity score against the configured threshold.
8. Return the predefined reference answer when sufficient relevance is found.
9. Abstain when no sufficiently relevant evidence is available.
10. Display the answer, intent, expected action, similarity score and supporting case ID through the Streamlit interface.

### 6. Installation and Execution

**Prerequisites:** Python and pip.

Install the required libraries:

```bash
python -m pip install streamlit scikit-learn
```

Run the application from the project root directory:

```bash
python -m streamlit run src/app.py
```

The application opens in the web browser.

### 7. Validation

The application was tested using three validation scenarios.

| Test ID | Test Scenario | Expected Behaviour | Result |
|---|---|---|---|
| T01 | Normal input | Retrieve the relevant reference answer | PASS |
| T02 | Empty input | Reject the empty question | PASS |
| T03 | Unsupported question | Abstain without returning an unsupported answer | PASS |

**Validation Summary:**

- Total test cases: 3
- Passed: 3
- Failed: 0

Detailed validation results are available in `output/validation-results.csv`.

### 8. Sample Application Behaviour

**Password Reset**

User Question: How do I reset access?

Assistant Response: Use account settings to request a reset.

**Billing Question**

User Question: How can I review an invoice?

Assistant Response: Contact billing support for invoice review.

**Unsupported Question**

User Question: What is the weather on Mars?

Assistant Response: No sufficiently relevant verified answer was found.

### 9. Assumptions and Limitations

- The application uses fictional practice data supplied for the internship task.
- Answers are retrieved from predefined reference records.
- TF-IDF and cosine similarity are used for text-based retrieval.
- The configured similarity threshold is 0.30.
- The application does not use a trained generative language model.
- Retrieval quality depends on the wording and coverage of the available knowledge-base questions.
- The application is a practice implementation and is not connected to any production customer-support system.

### 10. Conclusion

The Support Knowledge Assistant successfully integrates a structured knowledge base with a text-retrieval mechanism.

It retrieves relevant predefined answers, identifies support intents, provides supporting evidence and abstains when sufficient evidence is unavailable.

All three validation scenarios passed successfully. The project demonstrates a basic evidence-based customer-support knowledge retrieval workflow using Python and Streamlit.

---

**Project:** Swynex Technologies AI Internship – Task 02  
**Task:** Integrate Model with Knowledge Base  
**Data:** Fictional Practice Dataset