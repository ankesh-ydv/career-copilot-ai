# Video Demo Script - Career Copilot AI

**Duration:** 3 - 5 Minutes  
**Objective:** Walk through the student persona using the Streamlit dashboard, highlight the security redaction layer, and show the multi-agent workflow in action.

---

## ⏱️ Timeline & Scene Breakdown

### Scene 1: Introduction (0:00 - 0:45)
*   **Visual:** Show the landing page of the Streamlit app. An upload zone on the left for the Resume, a text box on the right for the Job Description.
*   **Voiceover:** "Hello! Welcome to Career Copilot AI, our Kaggle Capstone project for the Agents for Business track. Applying for jobs as a student is challenging, and data privacy is paramount. Career Copilot AI is designed to help students optimize their resumes and prepare for interviews securely, using Google's Agent Development Kit and Gemini."

### Scene 2: Upload & Security Layer (0:45 - 1:30)
*   **Visual:** The presenter uploads a sample resume (`data/sample_resume.txt`) containing simulated PII (e.g., `jane.doe@university.edu`, `+1-555-0199`).
*   **Visual Action:** Click the "Show Redacted Inputs" toggle. Show that the emails and phone numbers have been replaced with `[REDACTED_EMAIL_1]` and `[REDACTED_PHONE_1]`.
*   **Voiceover:** "Let's upload a student resume. Notice that before any data leaves this machine to the Gemini model, our local security layer automatically intercepts and redacts phone numbers, emails, and exact addresses. This guarantees student privacy."

### Scene 3: The Multi-Agent Workflow (1:30 - 2:45)
*   **Visual:** Click "Optimize Application". Show a spinner or progress bar. The UI updates dynamically:
    1.  *Tab 1: ATS Scoring & Gap Analysis*: Displays a score of 68%, missing keywords list, and formatting recommendations.
    2.  *Tab 2: Tailored Cover Letter*: Shows the generated cover letter draft.
    3.  *Tab 3: Interview prep panel*: Shows 5 mock questions categorized by "Technical" and "Behavioral" with answer tips.
*   **Voiceover:** "Behind the scenes, the Google ADK orchestrates five separate agents. The Job Analysis and Resume Analysis agents parse the input structure. The ATS Scoring agent computes compatibility, which then directs the Cover Letter and Interview Prep agents. You see the optimized ATS report, a cover letter mapped to key requirements, and targeted interview coaching questions tailored specifically to the resume's gaps."

### Scene 4: MCP Integration & Market Benchmarking (2:45 - 3:30)
*   **Visual:** Point to a sidebar section titled "Market Insights". Show salary averages and skill trends fetched via the Model Context Protocol (MCP) client.
*   **Voiceover:** "To ensure students have up-to-date information, our system integrates the Model Context Protocol. By querying an MCP server, the Job Agent pulls real-time salary ranges and trending technical tools for the job's region, giving the student leverage for negotiation."

### Scene 5: Conclusion & Wrap-up (3:30 - 4:00)
*   **Visual:** Show the project GitHub repository, the `roadmap.md`, and the `evaluation/` directory.
*   **Voiceover:** "Career Copilot AI provides a fully private, highly structured, and quantitative coaching loop. It shows how multi-agent architectures can solve real business and educational problems. Thank you!"
