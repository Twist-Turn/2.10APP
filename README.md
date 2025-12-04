
# Risk & Alert Dashboard — Bangladesh (Bangla-focused UI)
This is an enhanced Flask prototype for a Risk & Alert Dashboard focused on Bangladesh, with many interactive charts and English UI text.

## Highlights
- Map centered on Bangladesh
- Multiple interactive charts: time-series line charts, stacked area, bar charts, radar, and a heatmap-like grid
- UI labels in Bangla (Bengali) where appropriate
- Synthetic data generator producing time-series per-location for pest, disease, water, market, climate
- Dockerfile ready for HF Spaces or container deployment

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

