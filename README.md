# EcoWise AI — Dashboard

A Streamlit dashboard for the EcoWise AI multi-agent sustainability project.
Mirrors the sidebar + overview cards + stats layout from the reference app,
with the main panel showing the 8-agent pipeline (Planner → Report Generation).

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit prints (usually http://localhost:8501).

## Wiring it up

- `AI_MODEL`, `EMBEDDINGS`, `ARCHITECTURE` — replace with your actual config, or
  load from a config file / environment variables.
- `STATS` — replace with live counts from your database.
- The "Analyze a product" form currently just shows a placeholder message on
  submit — connect its `submitted` branch to your CrewAI pipeline and render
  the returned sustainability report.
