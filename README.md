# Workforce Gap Analyzer

A prototype exploring regional workforce-gap analysis using static demonstration data. It is not a live labour-market intelligence service.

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
2. The prototype evaluates its bundled demonstration dataset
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

This section supple## Data and validation status — 2026-12-16

- Job counts, salary bands, growth scores, and example shortages are static in-code demonstration data, not live market observations.
- Public dataset/API integration is listed as planned work; no live labour-market source or retrieval timestamp is implemented.
- No automated test suite or CI workflow was found in the inspected branch.
- Do not use current-looking counts or rankings for hiring, career, salary, or investment decisions until sourced data, geography, currency, retrieval dates, and validation are added.

d
- Identifying regional shortages of healthcare workers
- Mapping skills demand against available candidates

---

## Repository navigation

[Alphabetical file index](FILE_INDEX.md)
