# Neurosynth chi-squared explainer

This repository contains a static scrollytelling webpage that explains a simplified version of the Neurosynth association test.

## Structure

- `index.html`: main page structure
- `styles.css`: layout, typography, and animation states
- `main.js`: scroll-triggered reveals
- `figures/generate_figures.py`: generates the SVG figure assets, including the Nilearn glass-brain voxel panel
- `assets/figures/`: generated figures used by the page

## Local setup

1. Install dependencies with uv:

   ```bash
   uv sync
   ```

2. Generate the figure assets:

   ```bash
   uv run figures/generate_figures.py
   ```

3. Serve the site locally:

   ```bash
   python -m http.server 8000
   ```

4. Open `http://localhost:8000` in a browser.

## GitHub Pages

This project is path-safe for repository root deployment because all site assets are referenced with relative paths.

If you deploy from the repository root or from a `docs/` directory later, keep the current relative structure intact.
