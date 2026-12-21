# My apps
- `index.html`: catalogue page listing every app.
- `pie-horizon/`: past-only map of NZ PIE funds. Data lives in `funds.json`.
- `.github/workflows/update.yml`: weekly data job (does nothing until `fetch_funds()` in `pie-horizon/scripts/update.py` is finished and API secrets are added).
To add an app: make a new folder with its own `index.html`, then add a card to the top-level `index.html`.
