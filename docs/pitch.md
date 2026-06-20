# Pitch Presentation: Career Copilot AI

## 🎙️ Title Slide
*   **Project Name:** Career Copilot AI
*   **Subtitle:** Empathetic, Secure, Multi-Agent Application Tuning for Student Success
*   **Track:** Agents for Business (Kaggle Capstone)
*   **Presenter:** Kaggle Competitor Team

---

## 🛑 The Problem: The Student Job Application Trap
Applying for jobs is stressful, especially for students:
1.  **ATS Black Box:** Students submit hundreds of applications without knowing why they are rejected by Automated Tracking Systems (ATS).
2.  **Privacy Leakage:** Standard public AI tools require students to paste sensitive PII (emails, phone numbers, addresses) directly into web prompts.
3.  **Generic Cover Letters:** Template-based letters lack personalization, leading to poor response rates.
4.  **Lack of Targeted Prep:** Students prep for general questions rather than the specific skill gaps visible in their resumes compared to the job description.

---

## 💡 The Solution: Career Copilot AI
An intelligent, local-first application coach that uses a modular team of **Gemini-powered Agents** orchestrated by the **Google Agent Development Kit (ADK)**. 
It analyzes job descriptions and resumes, grades them against ATS algorithms, drafts hyper-targeted cover letters, and creates targeted interview prep guides—all while keeping personal candidate details **100% private** via an edge security redaction layer.

---

## ⚙️ How it Works (Under the Hood)
1.  **PII Guardrail:** Input texts are locally parsed. Email addresses, phone numbers, and location identifiers are redacted before sending anything to Gemini.
2.  **Job & Resume Parsing:** Parallel ADK agents decompose the inputs into rich structured metadata profiles.
3.  **ATS Scoring Agent:** Performs semantic gap analysis.
4.  **Generative Output Agents:** Cover Letter and Interview Prep agents ingest the gap profile and build custom assets.
5.  **MCP Integration:** Pulls current market salary baselines and trending skill demands to enrich recommendation cards.

---

## 📈 Business & Social Impact
*   **University Adoption:** Career centers can deploy this securely, ensuring student privacy compliance (FERPA/GDPR).
*   **Student Empowerment:** Increases interview conversion rates by focusing students' prep on actual weaknesses.
*   **Employer Fit:** Leads to better-aligned applications, saving recruiter screening time and improving matching efficiency.
