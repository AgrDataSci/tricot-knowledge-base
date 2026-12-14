# Papers about this repository

Two papers describe the knowledge base. Both point to the repository as the home of the current version.

| File | Holds |
|---|---|
| `paper.Rmd`, `paper.bib`, `elsarticle.cls` | A short software paper, rendered to `paper.pdf` by the GitHub Action `render-paper.yml` at each change |
| `report.yml` | Title, authors, logos, citation, acknowledgements and the AI statement of the working paper |
| `content/report.md` | The text of the working paper |
| `script/kb-figures.py` | Draws the two figures of the working paper from `index.json` and the topic map of `SKILL.md` |
| `output/` | The working paper as PDF for CGSpace, as Word for comments, its machine-readable summary, and the figures with their data |
| `maniva-logo.svg` | The maniva logo shown in the README |

## Working paper for CGSpace

The working paper reports Deliverable 5 of the CGIAR Digital Transformation Accelerator package AI Phenotyping Recommender for Late-Stage Breeding (Alliance_DTA_02PhenoRecommender), ABC 15, standardised operational guidelines for responsible AI breeding tool use and product advancement. The rules in `SKILL.md` and `people.md` are the guidelines this layer contributes. It follows the working paper type of [maniva-reports](https://github.com/AgrDataSci/maniva-reports) with the cgiar-dta theme, as the tricot-analysis-workflows and environment-data papers do.

Draw the figures, then render it from the root of this repository with a clone of maniva-reports beside it.

```bash
python3 docs/script/kb-figures.py
MANIVA_REPORTS=../maniva-reports python3 ../maniva-reports/script/render.py docs
MANIVA_REPORTS=../maniva-reports python3 ../maniva-reports/tests/check-report.py docs
```

The renderer needs the Python packages markdown and pyyaml, Google Chrome or Chromium for the PDF and pandoc for the Word file. Rendering from a folder outside maniva-reports needs its `claude-kauedesousa` branch until that branch is merged.

## Status

Draft for review by the authors. The counts in the text come from the files of this repository on 14 December 2026, and the pilot exchange was run on the same day. The analysis level is none, since the figures count the repository's own files. Set `approved: true` in `report.yml` once the authors approve the text, put the concept DOI of the repository in `colophon.citation` once Zenodo issues it, render again and deposit the PDF on CGSpace. Put the CGSpace handle in `colophon.handle` when CGSpace issues it.
