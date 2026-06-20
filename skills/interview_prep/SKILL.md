---
name: interview_prep
description: Formulates mock interview questions and evaluation criteria targeting resume skill gaps.
---

# Skill: Interview Preparation Guide Generator

## Objective
Generate customized technical and behavioral interview preparation packages to help students tackle identified skill gaps and demonstrate capabilities.

## Input Schema
```json
{
  "target_job_title": "string",
  "missing_keywords": ["string"],
  "experience_gap_analysis": "string"
}
```

## Output Schema
```json
{
  "questions": [
    {
      "id": "number",
      "type": "string",
      "question": "string",
      "intent": "string",
      "key_evaluation_rubric": ["string"],
      "sample_answer_tip": "string"
    }
  ]
}
```

## Execution Instructions
1. Inspect the missing keywords and gaps.
2. Draft behavioral questions targeted at finding evidence of those traits.
3. Draft technical scenario questions to test ability in missing domains.
4. Output grading criteria rubric for mock practice.
