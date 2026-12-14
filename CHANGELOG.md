# Changelog

This file records every release and every correction. Corrections never replace past content silently. Each entry under Corrections says what changed, why, and which commit changed it.

Changes made before this file existed are recorded in the [commit history](https://github.com/AgrDataSci/tricot-knowledge-base/commits/main). The packaged skill behind the release `skill-latest` is rebuilt on every change to the cards and carries its own content version in `index.json`. The numbered releases below are the ones archived on Zenodo.

## 1.0.0 (14 December 2026)

First release, archived on Zenodo (concept DOI [10.5281/zenodo.25207171](https://doi.org/10.5281/zenodo.25207171)).

### Added

- 72 long-format cards in `papers/`, 61 on the tricot team's own work and 11 on external literature curated by the core team to reduce team bias. 53 cover peer-reviewed sources. Every card has a handle or DOI and has been checked against its source by a person (`curated_card: yes`).
- 78 typed links between cards with terms from the Citation Typing Ontology, with their inverses, in `index.json` and `relations.jsonld`.
- `SKILL.md`, `AGENTS.md`, `INSTALL.md` and `llms.txt`, with rules for evidence boundaries, peer-review weighting, team and external sources, attribution and contact consent, and a topic map generated from the cards. Skill content version `29648da386b3`.
- `people.md` with 18 people, 15 of whom agreed to be suggested as contacts through an institutional channel.
- `scripts/check_cards.py`, which checks every card against the text of its PDF, and `reviews/`, the review records and the changes made to each card.
- `tests/`, the comparison of short and long cards and the adversarial evaluation of evidence boundaries and consent.
- `docs/paper.Rmd`, a draft software paper, and a working paper for CGSpace on Deliverable 5 of the CGIAR Digital Transformation Accelerator package AI Phenotyping Recommender for Late-Stage Breeding.
- `.zenodo.json`, `.gitattributes` and this changelog. The source PDFs in `papers-pdf/` stay on GitHub under their original licences and are left out of release archives and the Zenodo deposit. `papers-pdf/LICENSES.md` stays in.

### Known limits

- The knowledge base is a curated synthesis, not a systematic review. External cards add context but do not cover the wider literature.
- `scripts/build_index.py` warns that the team card `1000farms-2025-report` has a corporate author and no person in `people.md`.
- The adversarial evaluation in `tests/evidence-boundaries.md` has not yet been rerun on this version across assistants and models.

### Corrections

None yet.
