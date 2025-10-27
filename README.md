# Pickleball 101 Tutorial App

Interactive Streamlit app that explains the rules, strategy, and flow of a pickleball rally. Includes a court diagram and an animated point walkthrough to reinforce positioning and shot selection.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The app will launch in your browser (default: http://localhost:8501).

## Features

- Structured rules overview covering serve rotation, double bounce rule, kitchen etiquette, and scoring.
- Court layout diagram with labeled boundaries and non-volley zone.
- Strategy tab with actionable checklists and focus-specific drills.
- Animated doubles rally sequencing serve, return, third-shot drop, kitchen dinks, and a winning volley.
- Practice checklist to guide on-court sessions.

## Extending the App

- Swap the rally path with your own shot sequences in `build_rally_animation`.
- Add drill tracking by leveraging Streamlit widgets (sliders, checkboxes).
- Incorporate video or image uploads for personalized coaching notes.
