# AI Test Case Generator (Risk-Based QA Tool)

## Why I Built This
While working on QA-related problems, I noticed that most tools generate generic test cases without considering real-world risk or failure impact.

I wanted to build something that thinks more like a QA engineer — not just list scenarios, but prioritize and analyze them.

---

## What This Does
This tool takes a software requirement and generates structured test cases that include:

- Positive, Negative, Edge, and Security scenarios
- Example input data (not just theory)
- Priority (High/Medium/Low)
- Risk score (1–10)
- Failure impact explanation

---

## Live Demo
https://ai-testcase-generator-lsgj.onrender.com  
(Note: First load may take ~30 seconds due to free hosting)

---

## Example
Input:
"Banking login system with OTP and account lock"

Output includes:
- High-risk scenarios (brute force, session issues)
- Realistic test inputs
- QA-style prioritization

---

## Tech Used
- FastAPI
- Python
- Simple HTML/CSS

---

## What I Learned
- How to convert requirements into structured test logic
- Risk-based thinking in QA
- Building and deploying a full application end-to-end

---

## Future Improvements
- Add test case categorization by domain
- Integrate AI model for smarter generation
- Store test history

---

## Why This Matters
This project reflects how QA is evolving:
from manual scenario writing → to intelligent test generation
