---
name: ats_scoring
description: Compares resume competencies against job requirements to compute mismatch parameters.
---

# Skill: ATS Compatibility Scoring

## Objective
Assess keyword intersection and semantic alignment between a structured resume profile and a target job profile.

## Input Schema
```json
{
  "job_profile": {
    "hard_skills": ["string"],
    "soft_skills": ["string"],
    "experience_required": "string"
  },
  "candidate_profile": {
    "core_competencies": ["string"],
    "apparent_skill_gaps": ["string"]
  }
}
```

## Output Schema
```json
{
  "match_percentage": "number",
  "matched_keywords": ["string"],
  "missing_critical_keywords": ["string"],
  "experience_gap_analysis": "string",
  "recommended_resume_modifications": ["string"]
}
```

## Execution Instructions
1. Calculate direct overlap between candidate competencies and job hard/soft skills.
2. Formulate semantic similarity score.
3. Extract job keywords missing in the candidate profile.
4. Output formatting changes.
