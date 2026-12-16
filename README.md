# Workforce Gap Analyzer

**A regional workforce exploration and resume-matching prototype.**

This project demonstrates a city-based dashboard using bundled example records for jobs, companies, startups and recruiter contacts. It also includes a resume upload flow that compares extracted skills and experience against those same records.

## Data status

All bundled job openings, salaries, growth values, company/startup records, posting dates, shortage labels and rankings are illustrative demonstration data. They are not live vacancies, verified employer information, or measured labour-market statistics.

Do not use these records for hiring decisions, salary negotiation, career decisions, investment decisions, or claims about shortages in a real city. Live labour-market data integration has not been implemented.

## Current features

- City selection across the bundled example dataset.
- Job views for high-demand, high-pay, best-score, risky, emergency and new categories.
- Search and filter across bundled job records.
- Example company, startup and placement-contact panels.
- Resume upload and skill/experience matching against the bundled roles.
- Flask JSON endpoints serving the local demonstration records.
- A persistent UI notice and API metadata identifying the data as illustrative.

The scores and match percentages are heuristic outputs based on prototype fields. They are not validated labour-market forecasts or hiring recommendations.

## Resume upload safeguards

The Flask endpoint accepts PDF, DOCX and UTF-8 TXT resumes up to 5 MB. It applies document-specific checks, including PDF page limits, extracted-text limits, DOCX archive expansion limits, and invalid/binary text rejection.

The resume is processed in memory. It is not written to a permanent upload directory by the application. Resume matching uses a simple skills and experience heuristic; it is not an AI model, a calibrated applicant-tracking system, or a guarantee of interview selection.

## Run locally

Requires Python 3.11 or newer.

```bash
git clone https://github.com/Gitcoder12/Workforce-Gap-Analyzer.git
cd Workforce-Gap-Analyzer
python -m venv .venv
```

Activate the environment, install dependencies and run Flask:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000.

Do not open `index.html` directly: the dashboard uses the Flask API endpoints.

## Tests

```bash
python -m pip install -r requirements.txt pytest
python -m pytest -q
```

GitHub Actions compiles the application and tests, then runs the upload and API regression suite on pushes and pull requests targeting `main` or `unified`.

## API

- `GET /api/cities`
- `GET /api/jobs/<city>`
- `GET /api/companies/<city>`
- `GET /api/startups/<city>`
- `GET /api/officers/<city>`
- `POST /api/upload-resume`

These endpoints return prototype data, not live labour-market observations.

## Next development stage

1. Add traceable, dated public labour-market sources with geographic and currency metadata.
2. Separate observed vacancies from sample/demo entries.
3. Validate the role-ranking model against a documented dataset before presenting predictions.
4. Add consent, retention and deletion controls before any hosted resume-processing deployment.
5. Add source freshness and partial-failure indicators to live data integrations.

## License

MIT.
