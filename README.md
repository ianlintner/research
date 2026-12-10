# Ian Lintner — Research

Working papers, quantitative risk assessments, and reproducible empirical notes published at **[ianlintner.github.io/research](https://ianlintner.github.io/research/)**.

## Adding a New Paper

1. Create a folder under `papers/YYYY-MM-DD-short-slug/` containing `paper.md` plus optional `figures/` and `data/` subdirectories:

```markdown
---
title: Paper Title
date: 2026-12-10
kind: Working Paper
authors: Ian Lintner
summary: Concise two-sentence abstract shown in the index and header.
meta: 68 cited sources · CSV & figures
artifacts:
  - Summary CSV | data/summary_table.csv
---

## 1. Introduction
...
```

2. Build and preview locally (zero dependencies, Python 3.12+):

```bash
python3 scripts/build_site.py --out _site --base-path ""
python3 -m http.server --directory _site 8080
```

3. Push to `main` — `.github/workflows/pages.yml` builds and deploys automatically to GitHub Pages.
