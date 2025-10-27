# Interview Preparation Roadmap Generator
Multi-Agent AI system that generates role-specific interview preparation roadmaps from a company name and job description.

---

## Overview
This project uses a multi-agent architecture to parse job descriptions, infer interview processes, and build structured preparation roadmaps. Output is a clean JSON suitable for programmatic use or UI display.

---

## Features
- Intelligent JD parsing (technical skills, soft skills, tools, responsibilities)
- Company-specific interview patterns with fallback AI inference
- Multi-agent design: JDParserAgent, InterviewProcessAgent, RoadmapBuilderAgent
- Structured JSON output
- Extensible to web search and real-time data
- CLI / programmatic integration

---

## Architecture
Agents coordinate under an orchestrator:

- InterviewPrepAgent (Orchestrator)
   - JDParserAgent: extracts skills, tools, domain keywords
   - InterviewProcessAgent: returns company/role interview pattern and difficulty
   - RoadmapBuilderAgent: maps topics to rounds and constructs roadmap

Final output: Structured JSON Preparation Roadmap

---

## Agent Responsibilities

### JDParserAgent
- Parse job description using NLP (Gemini/LLM integration)
- Extract: technical skills, soft skills, tools, domain knowledge, responsibilities
- Map keywords to interview topics

### InterviewProcessAgent
- Maintain company-specific patterns (configurable)
- Infer interview rounds, difficulty, and estimated timeline for unknown companies

### RoadmapBuilderAgent
- Build roadmap organized by round type (Coding, System Design, MCQ, HR)
- Provide recommended preparation order, key skills, and estimated timeline

---

## Requirements
- Python 3.8+
- Google Gemini API key (or configured LLM)
- Python packages: google-generativeai, requests

Install dependencies:
```bash
pip install google-generativeai requests
```

---

## Quick Start (Local)
1. Set API key:
```bash
export GOOGLE_API_KEY="your-gemini-api-key"
# Windows PowerShell:
# setx GOOGLE_API_KEY "your-gemini-api-key"
```
2. Run demo:
```bash
python interview_prep_agent.py
```
3. Example outputs:
- roadmap_google_sde1.json
- roadmap_amazon_backend.json

---

## Usage (Programmatic)
Example:
```python
from interview_prep_agent import InterviewPrepAgent
agent = InterviewPrepAgent(api_key="your-gemini-api-key")

company = "Google"
role = "SDE-1"
jd = "Your job description here..."

roadmap = agent.generate_roadmap(company, role, jd)
agent.save_roadmap(roadmap, "roadmap_google_sde1.json")
```

Batch example:
```python
companies_roles = [
      ("Google", "SDE-1", jd_google),
      ("Amazon", "Backend Developer", jd_amazon),
]
for company, role, jd in companies_roles:
      roadmap = agent.generate_roadmap(company, role, jd)
      filename = f"roadmap_{company.lower()}_{role.replace(' ', '')}.json"
      agent.save_roadmap(roadmap, filename)
```

---

## Output Format (JSON)
Example:
```json
{
   "company": "Google",
   "role": "SDE-1",
   "rounds": [
      {"type": "Coding", "topics": ["Arrays", "DP", "Graphs"]},
      {"type": "System Design", "topics": ["Scalability", "Microservices"]},
      {"type": "HR", "topics": ["Behavioral Questions", "Communication"]}
   ],
   "difficulty": "Hard",
   "recommended_order": ["DSA", "Coding", "System Design", "Behavioral"],
   "estimated_prep_time_weeks": 6,
   "key_skills": ["Python", "Java", "Algorithms", "System Design", "REST APIs"]
}
```

---

## How It Works (Summary)
1. Input processing and validation
2. JDParserAgent extracts structured data from JD
3. InterviewProcessAgent provides or infers company/role pattern
4. RoadmapBuilderAgent maps skills to rounds and builds timeline
5. Output saved as JSON and returned to caller

---

## Skill-to-Round Mapping
| Skill keywords                                   | Round Type     |
|--------------------------------------------------|----------------|
| arrays, strings, linked list, trees, graphs, DP  | Coding         |
| OS, DBMS, networks, OOP                          | MCQ            |
| system design, scalability, HLD, LLD             | System Design  |
| behavioral, leadership, communication            | HR             |

---

## Pre-configured Companies (examples)
- Google — Difficulty: Hard; Focus: Algorithms, DSA, System Design; Duration: ~6 weeks  
- Amazon — Difficulty: Medium-Hard; Focus: Leadership Principles, DSA; Duration: ~4 weeks  
- Microsoft — Difficulty: Medium; Focus: Algorithms, System Design, Azure; Duration: ~3 weeks  
- Meta — Difficulty: Hard; Focus: Coding Patterns, System Design; Duration: ~5 weeks

(Extend or override patterns in InterviewProcessAgent configuration.)

---

## Customization
- Add new companies:
```python
self.company_patterns["your_company"] = {
   "difficulty": "Medium",
   "typical_rounds": ["Round 1", "Round 2"],
   "focus": ["Topic 1", "Topic 2"],
   "avg_process_weeks": 4
}
```
- Extend skill mapping in RoadmapBuilderAgent:
```python
self.topic_mapping["your_keyword"] = "Round Type"
```

---

## Deployment Options
- Vercel: use provided deploy script or run `vercel` (node CLI). Set GOOGLE_API_KEY in environment.
- Heroku: use provided Procfile; set config var `GOOGLE_API_KEY`.
- Railway/Render: connect GitHub repository; set environment variables.

Note: GitHub Pages supports only static sites; backend (Flask/Python) requires a platform with Python runtime.

---

## Troubleshooting
- Missing/invalid API key: ensure env var or parameter is set
- API rate limits: built-in delays configurable
- JSON parsing issues: fallback extraction included

---

## Code Structure (high level)
- interview_prep_agent.py
   - Dataclasses: InterviewRound, PreparationRoadmap
   - JDParserAgent
   - InterviewProcessAgent
   - RoadmapBuilderAgent
   - InterviewPrepAgent (Orchestrator)
   - main() demo

---

## References
- Google Gemini API docs: https://ai.google.dev/docs
- LangChain multi-agent patterns: https://python.langchain.com/docs
- Public interview resources: interviewing.io, Glassdoor, LeetCode discussions

---

## License & Author
Author: Aaryan Singh  
Purpose: Educational / demonstration project

---
This README focuses on structure and clarity. Extend agent logic and company patterns in the source code as needed.
