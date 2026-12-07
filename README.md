# Workforce Gap Analyzer

<!-- BOOK-NAV-START -->
## Contents

| Chapter | Type |
|---|---|
| 01 · [Overview](#overview) | Chapter |
| 02 · [Features](#features) | Chapter |
| 03 · [How It Works](#how-it-works) | Chapter |
| 04 · [Example](#example) | Chapter |
| 05 · [Tech Stack](#tech-stack) | Chapter |
| 06 · [Future Enhancements](#future-enhancements) | Chapter |
| 07 · [Research Potential](#research-potential) | Chapter |
| 08 · [Deployment (Render.com — free hosting)](#deployment-rendercom-free-hosting) | Chapter |
| 09 · [Local Installation](#local-installation) | Chapter |
| 10 · [Author](#author) | Chapter |
| 11 · [License](#license) | Chapter |
| 12 · [AI-maintained project notes (secondary — 2026-11-13)](#ai-maintained-project-notes-secondary-2026-11-13) | Chapter |
| 13 · [Engineering Audit & Handover — 2026-11-17](#engineering-audit-handover-2026-11-17) | Chapter |
| 14 · [Confirmed findings](#confirmed-findings) | Section |
<!-- BOOK-NAV-END -->

---


A web-based system that identifies workforce shortages across different regions by analyzing job demand and availability. The platform helps users discover high-opportunity professions based on local workforce gaps.

---

## Overview

Workforce Gap Analyzer focuses on detecting areas where specific jobs are lacking. By comparing demand for services with available workforce data, the system highlights professions that are in shortage within a region.

This enables users to identify opportunities and make informed career or business decisions.

---

## Features

* Search by location
* Identify job shortages in a region
* View high-demand professions
* Opportunity level classification (High / Medium / Low)
* Simple and intuitive interface

---

## How It Works

1. User enters a location
2. The system analyzes job demand and workforce availability
3. Outputs:

   * Jobs with shortages
   * Opportunity levels
   * Suggested high-demand professions

---

## Example

Input:
Hyderabad

Output:

* High Demand:

  * Electricians
  * Plumbers
  * Gardeners

* Medium Demand:

  * Delivery workers

* Low Demand:

  * Software engineers

---

## Tech Stack

* Frontend: HTML, CSS, JavaScript
* Backend (planned): Node.js / Python
* Data Source (planned): Public datasets / APIs

---

## Future Enhancements

* Real-time job data integration
* Map-based visualization
* Predictive demand analysis
* User-specific recommendations
* Data-driven dashboards

---

## Research Potential

This project can be extended into research focusing on:

* Labor market demand-supply analysis
* Workforce shortage prediction models
* Regional employment optimization

---

## Deployment (Render.com — free hosting)

1. Fork this repository on GitHub.
2. Go to [https://render.com](https://render.com) and sign in with GitHub.
3. Click **New → Web Service** and connect your forked repository.
4. Render will auto-detect the `render.yaml` configuration.
5. Click **Deploy** — your app will be live at a public URL within minutes.

---

## Local Installation

```bash
git clone https://github.com/Gitcoder12/Workforce-Gap-Analyzer.git
cd Workforce-Gap-Analyzer
```

Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask server:

```bash
python app.py
```

Then open your browser and go to:

```
http://localhost:5000
```

> **Note:** Do **not** open `index.html` directly in your browser. The app requires the Flask server to be running because all job data and the Resume AI feature are served through Python API endpoints.

---

## Author

Dharavath Satvik

---

## License

MIT License


---

## AI-maintained project notes (secondary — 2026-11-13)

This section supplements the maintainer-authored README above. The original text has been restored verbatim from Git-history baseline `c3d5042902e4eb62d1d7bac15543f46f686a919f`; this addendum does not replace or certify the original claims.

- The source tree, runtime data and tests are the implementation source of truth. Roadmap items, draft PRs and AI-generated descriptions are not shipped features by themselves.
- Preserve existing maintainer-provided data. Never replace real data with synthetic or placeholder records. Clearly label and isolate test fixtures.
- Mark unverified sources, IDs, records, metrics and external claims as unknown/unverified instead of guessing.
- Verify setup, execution, test commands and public claims against the exact current commit before using this project in a job, research or academic application.
- See [MODEL_AUDIT_ROUTER.md](MODEL_AUDIT_ROUTER.md) for the independent model review and merge gate.

---

## Engineering Audit & Handover — 2026-11-17

**Review scope:** default branch `main`; static inspection of `app.py`. Runtime tests were not executed.

### Confirmed findings
- `JOBS_DATA` is an in-code dataset in `app.py`, with sample roles, salary bands, opening counts, growth scores, and generic company labels such as `Various` / `Various Tech`.
- The inspected data is not evidence of live job-market retrieval. Do not present its openings, salaries, growth scores, or rankings as current market facts.
- `KNOWN_SKILLS` is also a static list; it is not a live skills taxonomy.

### Next actions
1. Clearly label the current records as illustrative/demo data in the UI and API.
2. Add source, retrieval date, geography, currency, and provenance fields before presenting real market metrics.
3. Add tests for location lookup, empty results, malformed inputs, and the resume/skills analysis routes.

**Verification status:** static source inspection only; API behavior, deployment, and tests remain unverified.

---

## Examples Used
- Comparing electrician demand and availability in Hyderabad
- Identifying regional shortages of healthcare workers
- Mapping skills demand against available candidates

