---
name: cover_letter
description: Drafts a tailored cover letter aligning student experiences with target job descriptions.
---

# Skill: Cover Letter Generation

## Objective
Write a professional, targeted, and compliant cover letter linking student projects and background to employer requirements.

## Input Schema
```json
{
  "candidate_profile": "object",
  "job_profile": "object",
  "ats_insights": "object"
}
```

## Output Schema
```json
{
  "cover_letter_draft": "string",
  "key_highlights_addressed": ["string"]
}
```

## Execution Instructions
1. Use standard business format placeholders for headers.
2. Link student's strongest projects to the most crucial hard skills in the job.
3. Integrate missing keywords naturally to optimize ATS index scoring.
4. Ensure tone is proactive and polished.
