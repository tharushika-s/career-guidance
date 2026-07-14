# Pathway — Career & Skills Guidance Prototype
Built for Data Odyssey 2026 (Smart Education / Decision Intelligence theme)

## What this is
A Flask prototype with three guided sections:
1. **After O/L** — interest quiz → recommended A/L stream + career fields, with a note
   on the Foundation Programme alternative to A/Levels.
2. **After A/L** — pick a stream + career field → side-by-side comparison of every
   realistic pathway in (state university, private university, foundation, TVEC, etc.)
   with cost, duration and admission difficulty.
3. **Job Market** — select current skills + a target job → match score, skill gap
   breakdown, and recommended courses to close each gap.

All data (`seed.py`) is **mock/sample data** standing in for real labour-market and
education data (job postings, TVEC catalog, MoE/university stats) — swap it out before
using this beyond a demo.

There's also a **4th section — Ask Pathway** — a chatbot for general job-market questions,
powered by the Claude API.

## Run it locally

```bash
pip install -r requirements.txt
python3 seed.py     # creates & populates career.db (SQLite)
python3 app.py       # starts the dev server on http://localhost:5000
```

## Setting up the chatbot (required for the "Ask Pathway" section)

The chatbot calls the Claude API, so it needs an API key:

1. Go to **https://console.anthropic.com** and sign up / log in
2. Go to **API Keys** and create a new key (starts with `sk-ant-...`)
3. Set it as an environment variable before running the app:

   **Mac/Linux:**
   ```bash
   export ANTHROPIC_API_KEY="sk-ant-your-key-here"
   python3 app.py
   ```
   **Windows (Command Prompt):**
   ```bash
   set ANTHROPIC_API_KEY=sk-ant-your-key-here
   python app.py
   ```
   **Windows (PowerShell):**
   ```powershell
   $env:ANTHROPIC_API_KEY="sk-ant-your-key-here"
   python app.py
   ```

   You'll need to set this every time you open a new terminal — or add it to a `.env` file
   / your system environment variables if you want it to persist.

⚠️ **Never commit your API key or upload it anywhere public** (GitHub, WhatsApp, etc.) —
treat it like a password. Anthropic gives new accounts some free credits, which is enough
for demo/testing use.

If the key isn't set, every other part of the site still works fine — only the "Ask Pathway"
chat page will show a message asking you to set it up.

## Structure
- `models.py` — SQLAlchemy models: Stream, CareerField, Pathway, Skill, Job, Course
- `seed.py` — populates the database with sample Sri Lanka-context data
- `app.py` — Flask routes for all three sections
- `templates/` — Jinja2 templates
- `static/css/style.css` — design system (navy/gold/teal palette, "route" motif)

## Next steps for the full build
- Replace mock data with real job postings (scraped or API), the TVEC course catalog,
  and Dept. of Census & Statistics / university admission data.
- Make the O/L interest quiz more robust (multiple weighted questions instead of one).
- Add the employer-facing side, salary/ROI prediction, or other extensions you're
  planning as differentiators.
