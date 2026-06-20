# Kaggle Capstone Judging Criteria Mapping

This document demonstrates how Career Copilot AI aligns with the Kaggle Capstone judging dimensions for the **Agents for Business** track.

---

## 1. Business Impact & Practicality (Weight: 25%)
*   **Target Problem**: The low conversion rates of generic student applications and the risk of exposing personal PII to public AI platforms.
*   **Solution Value**: Offers career centers and students a secure, private assistant that makes resume matching, cover letter tailoring, and interview prep highly specific.
*   **Practicality**: Standard Streamlit UI provides low friction. The localized PII redactor removes compliance bottlenecks (e.g., FERPA / GDPR concerns in universities).

---

## 2. Agentic Architecture & Workflow Design (Weight: 25%)
*   **Framework**: Built using the **Google Agent Development Kit (ADK)**, utilizing its state-of-the-art DAG/Graph workflows (`google.adk.Workflow`).
*   **Orchestration**: Splits parsing in parallel (Job + Resume Analysis), aggregates data into the matching stage (ATS Scoring), and branches downstream conditionally to specialized output agents (Cover Letter, Interview Prep).
*   **Extensibility**: Explicit Model Context Protocol (**MCP Client**) capability allows agents to dynamically call tools exposed by active servers for live job details, salary lookups, or system files.

---

## 3. Technical Implementation & Quality (Weight: 20%)
*   **Code Design**: Highly modular structure with separate packages for security, agents, custom skills, evaluation, frontend, and tests.
*   **Day 3 Agent Skills Pattern**: Custom skills are structured as individual folders with their own declarative `SKILL.md` configurations outlining JSON schemas for inputs/outputs, making them completely reusable.
*   **Robustness**: Implements fallback mechanisms and input boundaries (PII redaction is validated client-side, bypassing external API network dependencies).

---

## 4. Security, Privacy & Ethics (Weight: 15%)
*   **Local Processing Guardrails**: PII filter (`security/redactor.py`) utilizes local regex and metadata scanning to anonymize names, phone numbers, and email patterns *prior* to sending LLM payloads.
*   **Data Minimization**: No student information is persisted or sent unredacted, avoiding leaks and unauthorized training data collection.

---

## 5. Evaluation & Validation Strategy (Weight: 15%)
*   **Benchmark Harness**: Located in the `evaluation/` directory.
*   **Structured Test Cases**: `evaluation/test_cases.json` tracks mock student profiles to measure redaction success, scoring variance, and response accuracy.
*   **Unit Tests**: Integrates `pytest` assertions on security routines to ensure continuous integration quality.
