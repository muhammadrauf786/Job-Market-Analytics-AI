# Product Requirements Document (PRD)

**Project Title:** Job Market Analytics AI
**Category:** Python - Advanced Scrapers & Automation
**Target Audience:** Job Seekers, Economists.

## 1. Executive Summary & Objective
Which programming language is actually in demand right now? The "Job Market Analytics AI" scrapes 500 job postings for a keyword (e.g., "Software Engineer") from Indeed/LinkedIn. It uses AI to extract required skills, salaries, and remote status, generating a Pandas report of the most valuable skills to learn.

## 2. Core Features & Capabilities
- **Bulk Scraping:** Iterates through pagination to scrape hundreds of job descriptions.
- **Entity Extraction:** The LLM is prompted to extract an array of skills from messy job descriptions (e.g., "We are looking for someone with 3 years of React and Node" -> `["React", "Node"]`).
- **Frequency Analysis:** Pandas counts the occurrences of each skill to rank the top 10 most requested technologies.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Data Mining.
- **Dependencies:** `beautifulsoup4`, `requests`, `pandas`, `openai`, `python-dotenv`.

### 3.1 Required Directory Structure
```text
Job_Market_Analytics_AI/
├── Job_Market_Analytics_AI_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── job_scraper.py
│   ├── skill_extractor.py
│   └── report_generator.py
└── tests/
    ├── __init__.py
    └── test_job_mining.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Career/Data Science" style. Includes a "White-Hat Educational Disclaimer".
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup Job Market Analytics repo`.
  - **Commit 2:** Message: `Add paginated job board scraping logic`.
  - **Commit 3:** Message: `Add LLM skill extraction and Pandas frequency counting`.

## 5. Security & Edge Cases
- **IP Blocking:** Job boards aggressively block rapid requests. The script MUST implement a randomized `time.sleep(random.uniform(2, 6))` between pagination requests to avoid IP bans.
