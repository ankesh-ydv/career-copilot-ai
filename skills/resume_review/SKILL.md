---
name: resume_review
description: Parses and reviews a student resume, extracting qualifications and flagging weaknesses.
---

# Skill: Resume Review & Analysis

## Objective
Analyze structural text inputs corresponding to a student's resume. Extract competence vectors, historical projects, degree info, and outline gaps in relation to standard industry roles.

## Input Schema
```json
{
  "resume_text": "string"
}
```

## Output Schema
```json
{
  "core_competencies": ["string"],
  "work_experience_summary": [
    {
      "role": "string",
      "company": "string",
      "duration": "string",
      "highlights": ["string"]
    }
  ],
  "education": [
    {
      "degree": "string",
      "major": "string",
      "institution": "string",
      "graduation_year": "string"
    }
  ],
  "projects": [
    {
      "title": "string",
      "description": "string",
      "technologies": ["string"]
    }
  ],
  "apparent_skill_gaps": ["string"]
}
```

## Execution Instructions
1. Filter input string to replace potential PII markers if they are not pre-redacted.
2. Segment text into sections (Experience, Projects, Education, Skills).
3. Populate corresponding JSON structure and return format.
