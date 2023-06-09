# Job Market Analytics AI

A Data Mining pipeline that scrapes job postings from boards and uses an LLM to extract requested skills, outputting a frequency analysis of the most in-demand technologies.

## Features
- **Bulk Scraping & Anti-Ban:** Iterates through pagination with randomized `time.sleep` intervals to avoid aggressive IP blocks.
- **LLM Entity Extraction:** Accurately pulls technical skills out of unstructured job descriptions.
- **Pandas Reporting:** Generates a clean frequency count to reveal the top 10 most requested technologies.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   ```

## Usage
Run the pipeline via CLI:
```bash
python -m src.report_generator --keyword "Data Scientist" --pages 3
```

> **White-Hat Educational Disclaimer:** This tool is for educational purposes. Web scraping major job boards often violates their Terms of Service. Be respectful, respect rate limits, and do not use for commercial spam or DDOSing.
