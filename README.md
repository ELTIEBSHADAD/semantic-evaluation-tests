# Semantic Evaluation QA

**AI-Powered Hallucination Detection Using Natural Language Inference (NLI)**

## Project Overview

Semantic Evaluation QA is a Python-based application designed to evaluate claims against provided evidence using Natural Language Inference (NLI).

The system classifies claims into three categories:

- **Supported:** The evidence supports the claim.
- **Contradicted:** The evidence contradicts the claim.
- **Not Verifiable:** The evidence does not provide sufficient information to verify the claim.

The application provides confidence scores and stores evaluation results in a persistent SQLite database.

## Key Features

- NLI-based semantic evaluation.
- Hallucination detection through evidence-claim comparison.
- Three classification outcomes.
- Confidence scores and classification breakdown.
- Persistent SQLite evaluation history.
- Evaluation history dashboard.
- CSV export.
- Streamlit user interface.
- Pytest automated testing.

## Technology Stack

- Python
- Streamlit
- PyTorch / NLP model dependencies
- SQLite
- Pandas
- Pytest

## Project Structure

```text
semantic-evaluation-qa/
│
├── app.py
├── semantic_evaluator.py
├── database.py
├── test_semantic_evaluator.py
├── test_streamlit.py
├── requirements.txt
├── .github/
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/ELTIEBSHADAD/semantic-evaluation-tests.git
```

Navigate to the project directory:

```bash
cd semantic-evaluation-tests
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit in your browser.

## Run Automated Tests

```bash
pytest -v
```

### Current Test Results

| Test Case | Result |
|---|---|
| Supported claim | PASSED |
| Contradicted claim | PASSED |
| Not verifiable claim | PASSED |
| Empty evidence validation | PASSED |

**Total: 4 tests passed.**

## Evaluation Examples

| Evidence | Claim | Expected Result |
|---|---|---|
| Founded in 2020 | Founded in 2020 | Supported |
| Founded in 2020 | Founded in 2022 | Contradicted |
| Founded in 2020 | Has 500 employees | Not Verifiable |

## Database

The application uses SQLite to store evaluation history, allowing results to remain available between application sessions.

Users can review previous evaluations and export their history as CSV.

## Project Purpose

This project demonstrates practical skills in:

- AI Quality Assurance
- LLM and NLP Evaluation
- Semantic Testing
- Python Development
- Test Automation
- Database Integration
- QA Reporting

## Author

**ELTIEB SHADAD**

AI QA Engineer | LLM Evaluation & Automation | Python & Streamlit

GitHub: https://github.com/ELTIEBSHADAD

LinkedIn: https://www.linkedin.com/in/eltieb-shadad-4161a575