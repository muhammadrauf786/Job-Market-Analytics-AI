# Job Market Analytics AI: Skill Frequency Sketch

A Python sketch of labour market analysis: collect job postings, extract requested skills with a language model, and rank skill frequency with Pandas. The pipeline shape is real. The postings are not.

Write-up with honest limits: https://muhammadrauf.com/job-market-analytics-ai-in-demand-skills/

## Honest scope first

This is an educational pipeline sketch, not labour market evidence. Read this before choosing a course from its ranking.

- The scraper never requests the job board. It prints a search address, sleeps two to six seconds, and appends the same five invented job sentences once per page. Python always ranks first and SQL second, whatever the keyword. No invented data label reaches the CSV.
- The browser user agent headers are prepared for a request that is never made. There is no robots or terms check, no honest identification, and no block page handling.
- Salary and remote status are promised in the plan and never extracted. Company, location, seniority, posting date, and source address are discarded, so deduplication and slicing are impossible.
- Without a model key, extraction returns Python and Mock Skill for every job, with the warning printed to the terminal only. Client construction happens before the key check, so a clean machine can raise first.
- Counting is mentions, not share of postings. Normalisation is trim and lowercase only, so Node, Node.js, and NodeJS split, and duplicates inside one posting count repeatedly. No sample size, date range, or denominator is recorded.
- Model output is unvalidated: short replies drop jobs silently, flat string lists extend character by character, non string skills crash normalisation. Posting text rides into the prompt with no separation from analyst instructions.
- The CSV filename comes from the keyword and overwrites the previous run. Skill text is written unchecked, including spreadsheet formula risk. Page count and keyword are unvalidated.
- The old README contained a key shaped value in its setup example, removed here. If it was ever real, revoke and rotate it, because history keeps it.
- Requirements are unpinned and the test runner is missing from them. The model name is hardcoded with no timeout, retry, or cost cap.

## What is in the code

- Job scraper: search address printing, invented postings, randomised sleep.
- Skill extractor: model batch extraction, or dummy Python and Mock Skill without a key.
- Report generator: command line entry point, Pandas frequency count, CSV export, top ten printout.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Job-Market-Analytics-AI.git
cd Job-Market-Analytics-AI
pip install -r requirements.txt
python -m src.report_generator --keyword "Data Scientist" --pages 3
```

## Configuration

Environment variable names referenced by the code:

- `OPENAI_API_KEY`

Use placeholders only in documentation, never a real secret or key. Job description text leaves your machine in the model request when a key is set.

## Testing

One test covers the no key extractor path by clearing the key after construction. No test covers the scraper, synonym merging, duplicate postings, or malformed model replies, and the test runner is missing from requirements.

No job board, dependency, or model was run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Real permitted postings or loud failure. No invented sentences, sample data labelled inside the report.
2. Terms and robots checked first, official feeds preferred, honest user agent, skipped pages recorded.
3. Metadata kept per posting: company, location, remote status, salary band, seniority, date, source address.
4. Salary and remote extraction as planned, validated model output, key checked before client construction.
5. Synonym normalisation, once per posting counting, share of postings with visible denominator and date range.
6. Dated history that never overwrites, formula escaping, meaningful exit codes, pinned requirements.

## Disclaimer

Major job boards often forbid scraping. Check terms before automated access, prefer official feeds or APIs, respect rate limits, and never present invented or dummy data as labour market evidence.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Invented postings must never be presented as market data, and no ranking ships without a visible sample size.

## License

MIT, see [LICENSE](LICENSE).
