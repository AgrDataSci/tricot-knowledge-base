<!-- badges: start -->
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25207171.svg)](https://doi.org/10.5281/zenodo.25207171)
[![Build index](https://github.com/AgrDataSci/tricot-knowledge-base/actions/workflows/build-index.yml/badge.svg)](https://github.com/AgrDataSci/tricot-knowledge-base/actions/workflows/build-index.yml)
[![ProjStatus](https://www.repostatus.org/badges/latest/active.svg)](https://www.repostatus.org/#active)
[![Lifecycle](https://img.shields.io/badge/lifecycle-stable-brightgreen.svg)](https://lifecycle.r-lib.org/articles/stages.html#stable)
[![License](https://img.shields.io/badge/license-CC%20BY%204.0-blue.svg)](https://creativecommons.org/licenses/by/4.0/)
<!-- badges: end -->

<a href="https://github.com/AgrDataSci/maniva"><img src="docs/maniva-logo.svg" alt="Part of maniva" height="64" align="right"></a>

# Evidence base on product testing with users in agriculture

*An AI-ready synthesis of the literature*

> Kauê de Sousa, Brayden Youngberg, Rachel Chase, Marie-Angélique Laporte

An AI-ready knowledge base of the open-access literature on tricot, on-farm testing and product testing with farmers and consumers. Each paper, report or guide is distilled into a verified markdown card with the questions it answers, its main argument, methods, stated limitations, key numbers with their primary sources, and links to the underlying data and code.

## Use it

You need no installation and no code.

1. Copy the maniva link.
   ```text
   https://github.com/AgrDataSci/maniva
   ```
2. Paste it into Claude or ChatGPT, on the website or the phone app. These are the assistants we test maniva with. Gemini and Copilot give weaker answers for now, and others such as DeepSeek are untested. If you try one, [tell us how it went](https://forms.gle/iJqjqCWhWVify6mH6).
3. Ask your question in your own words, for example "How many farms does a tricot trial need, and what does the evidence say?"

The assistant answers from the paper cards, names the people behind each finding and links the papers. To keep the answer to the published evidence, paste this repository's link instead, `https://github.com/AgrDataSci/tricot-knowledge-base`. The [glossary](https://github.com/AgrDataSci/maniva/blob/main/GLOSSARY.md) explains words such as paper card and skill.

**AI assistants.** Read [`AGENTS.md`](AGENTS.md), then [`SKILL.md`](SKILL.md) for the answering rules and the topic map of cards, and [`people.md`](people.md) before crediting or suggesting anyone.

Most cards cover the tricot team's own work. Others cover external literature, such as participatory plant breeding, on-farm experimentation and data principles, curated by the core team to give context and reduce team bias. Each card's `source` field says which it is (`team` or `external`). A card is `team` when at least one author is listed in [`people.md`](people.md).

The repository works as a [Claude skill](SKILL.md), so an AI assistant can answer questions the way a colleague who knows this literature, and the people behind it, would. It credits the authors by name, reports numbers with their primary sources, says where the evidence is thin and, where authors agree, suggests who to talk to next. The cards are plain markdown, so people and other AI tools can read them directly.

This is the literature layer of [maniva](https://github.com/AgrDataSci/maniva), an open commons for agricultural research, alongside [tricot-protocols](https://github.com/AgrDataSci/tricot-protocols) and [tricot-data](https://github.com/AgrDataSci/tricot-data).

## What you can ask

- How many farmers and entries does a tricot trial need?
- Are farmer rankings valid compared with researcher measurements?
- How do I get yield data that a release committee will accept?
- How does tricot compare in cost and impact with RCBD trials or group PVS?
- What does the evidence say about climate effects on variety performance?
- How do I analyze tricot rankings in R, and with which packages?
- How can tricot test consumer preferences or new product concepts?
- How can I work with women in tricot trials?

## Status

<!-- status:start -->
| | Count |
|---|---|
| Source documents in `papers-pdf/` | 72 |
| Cards in `papers/` | 72 (61 team, 11 external) |
| Cards still waiting for a handle or DOI | 0 |
| Peer-reviewed cards | 53 (19 not peer-reviewed) |
| Cards checked by a person (`curated_card: yes`) | 72 of 72 |
| People in `people.md` | 18 (15 agreed to be contacted, 3 pending, 0 declined) |
| Links between cards | 78 |
<!-- status:end -->

Every source document has a long-format card. `python scripts/build_index.py` refreshes this table, lists the cards that still need a handle, counts peer-reviewed and person-checked cards, and `index.json` records the current version.

### What the cards cover

| Topic | Cards |
|---|---|
| Pre-breeding with genebanks (Seeds for Needs) | mancini-2017-scirep, fadda-2020-fps, gesesse-2023-pnas, tanaka-2021-tag |
| Origins, guides and the handbook | vanetten-2011-idsbull, vanetten-2019-expagric, steinke-2016-guide, vanetten-2020-guide, vanetten-2020-rtbwp, desousa-2024-asd, chase-2026-book |
| Data quality, motivation and impact | steinke-2017-asd, beza-2017-plosone, gotor-2021-fsufs, occelli-2024-agecon, nabateregga-2025-eja, ulzen-2025-agrirxiv |
| Participatory research, citizen science and on-farm experimentation | hansson-2019-ejps, vandegevel-2020-asd, kool-2020-expagric, laajaj-2020-scirep, cairns-2025-ppp, occelli-2026-ahv |
| Climate, genomics and analysis methods | vanetten-2019-pnas, desousa-2021-commsbio, brown-2022-cropsci, dorado-2026-tag, vanetten-2023-pnas, cairns-2026-jxb |
| Software and data standards (R packages, ClimMob, Sikia, BrAPI, ontologies, FAIR and CARE) | turner-2020-compstat, desousa-2023-softwarex, desousa-2020-joss, desousa-2023-joss, quiros-2024-compag, goormachtigh-2026-flyer, selby-2025-database, carroll-2020-dsj, dumschott-2023-fps, arnaud-2023-jsfa |
| Crop applications | nanyonjo-2024-cropsci (cassava), daudi-2026-fes (groundnut), kadege-2026-fsufs (common bean), kang-2025-expagric and sharma-2025-jafr (potato), voss-2025-ppp (amaranth), mulatu-2024-slides and jorgensen-2026-gse (forages, Ethiopia and Norway) |
| Consumer preferences, trait prioritization and product concept testing | moyo-2021-fsufs, alamu-2023-jsfa, olaosebikan-2023-jsfa, thiele-2021-ijfst, occelli-2024-natplants, donovan-2025-expagric, rutsaert-2023-mib, rutsaert-2023-cimmyt, mbugua-2024-mib, mawia-2025-fsufs |
| Gender, inclusion and farmer feedback | teeken-2021-fsufs, voss-2021-outlook, voss-2023-fsoc, cairns-2025-ppp, teeken-2023-slides, kadege-2026-fsufs, schumann-2024-ux, muller-2025-ux, steinke-2019-plosone |
| Costing on-farm testing | angudubo-2026-guide (costing template), angudubo-2026-zari (maize, Zambia), angudubo-2026-naro (common bean, Uganda), desousa-2024-asd (potato, Rwanda), occelli-2024-agecon (bean, Central America) |
| Mainstreaming in breeding | 1000farms-2025-report, howland-2025-report |

---

*The rest of this page is for people who work with the files and code directly.*

## Install as a skill

**In Claude.** Download the [latest skill package](https://github.com/AgrDataSci/tricot-knowledge-base/releases/latest/download/tricot-knowledge-base.zip) and upload it under Customize > Skills. Code execution must be on, and on Team or Enterprise plans an owner may need to allow skills. Claude loads `SKILL.md`, with its rules and topic map, whenever a question touches tricot or on-farm testing, and opens only the cards it needs.

**In Claude Code.** Clone the repository into your skills directory, or install it from the [maniva](https://github.com/AgrDataSci/maniva) repository once its plugin marketplace is published.

**By sharing the link.** Paste the repository link into an assistant with web access. It reads [`AGENTS.md`](AGENTS.md) and [`SKILL.md`](SKILL.md), answers from the live files, and offers to install the skill so the link is not needed next time. It installs nothing without the user's agreement.

**With other AI tools or by hand.** Start from the topic map in [`SKILL.md`](SKILL.md) or the full table in [`index.md`](index.md), then open the relevant cards in [`papers/`](papers/). Each card names an open full-text copy and, where available, the dataset behind the paper.

## What's inside

```
tricot-knowledge-base/
├── SKILL.md               # skill instructions, version and topic map of the cards (map generated)
├── index.md               # full table of cards with the gist of each paper (generated)
├── INSTALL.md             # how the assistant helps a user install the skill
├── people.md              # who is behind the papers, naming and contact consent
├── AGENTS.md              # entry point for AI agents reading the repository
├── llms.txt               # short machine-readable map of the repository
├── index.json             # machine-readable index with version, card hashes and links (generated)
├── relations.jsonld       # links between cards as JSON-LD with the CiTO vocabulary (generated)
├── papers/                # one card per paper, named <id>.md
├── papers-pdf/            # source PDFs used to build the cards (not part of the skill or the Zenodo archive)
│   └── LICENSES.md        # licence and source of every PDF
├── TEMPLATE.md            # template for new cards
├── scripts/
│   ├── build_index.py     # rebuilds the index, version and index.json from the cards
│   └── check_cards.py     # checks every card against the text of its PDF
├── reviews/               # review records and the changes made to each card
├── tests/                 # evaluation of card formats and evidence boundaries
├── docs/                  # a short software paper and a working paper for CGSpace
├── CHANGELOG.md           # every release and correction
├── .github/workflows/     # rebuilds the index on every push to main and renders the paper
├── CITATION.cff
├── .zenodo.json           # metadata for the Zenodo archive of each release
└── LICENSE
```

## How papers connect

Papers build on each other. A card can declare its links in a `relations` list in its front matter, using terms from the [Citation Typing Ontology (CiTO)](http://purl.org/spar/cito/), for example:

```yaml
relations:
  - extends: mancini-2017-scirep
  - citesAsDataSource: desousa-2024-asd  # cites over 150,000 farmers; the source reports about 150,000 plots
```

The terms in use are `extends`, `reviews`, `discusses`, `updates`, `usesDataFrom`, `usesMethodIn`, `citesAsDataSource`, `agreesWith` and `disagreesWith`. `scripts/build_index.py` checks that every term and target is valid, adds the inverse links (for example `isExtendedBy`) and writes the graph to `index.json` and to [`relations.jsonld`](relations.jsonld) for ontology tools. The assistant follows these links to tell a line of work in order, for example from genebank evaluation with farmers (mancini-2017-scirep) to crowdsourced testing (vanetten-2019-pnas), 3D-breeding (desousa-2021-commsbio) and genomic selection with farmer scores (gesesse-2023-pnas), and to flag numbers that a later paper reports differently from the original.

Tagging keywords with AGROVOC terms and traits with Crop Ontology identifiers is a possible next step.

## People behind the papers

[`people.md`](people.md) lists the core team and the authors who agreed to be part of the knowledge base, with their preferred names, affiliations at the time of their latest paper, topics, the cards they led (as first author, senior author or the researcher responsible) and the cards they co-authored, and two consent fields. The skill uses it to credit people the way a colleague would ("Jill Cairns and colleagues argue..." or "in work led by Joost van Heerwaarden"), never to speak for them. It suggests a person as a contact only when they agreed, and only through an institutional email or profile page. Personal emails and phone numbers are never shared.

All consent fields start as `pending`. Update a row only after the person replies.

## Staying current

The repository is organic, so the installed skill can fall behind. Three pieces keep it current.

- **A version.** `scripts/build_index.py` computes a version from the content of every card, `people.md`, `INSTALL.md` and the instructions in `SKILL.md`, and writes it to `SKILL.md` and `index.json`. Unchanged content keeps the same version and date.
- **An automatic rebuild.** A GitHub Action reruns the script on every push to `main` that touches cards, `people.md` or `SKILL.md`, so the live repository always advertises its current version.
- **A check in the skill.** Once per conversation, the assistant fetches the live `index.json`, compares versions, and fetches only what changed, including the instructions in `SKILL.md`. If web access is off, it uses the installed copy.

The check needs the assistant to be able to fetch from `raw.githubusercontent.com` or `github.com`. Where that is blocked, reinstall the skill after major updates, or install it in Claude Code as a git clone and pull.

## Paper cards

Every card follows the long format in [`TEMPLATE.md`](TEMPLATE.md). It has YAML metadata (DOI, open copy, license, data, software, keywords, a one-line gist), questions the paper answers, a summary of 400 to 500 words in our own words (shorter for short sources such as slides and conference papers), methods in brief, stated limitations, a key-numbers table and notes. In our test the long format answered expert questions better than a summary alone (see [`tests/comparison-short-vs-long.md`](tests/comparison-short-vs-long.md)).

Five rules make the cards trustworthy.

- **Every number is checked against the PDF.** `scripts/check_cards.py` matches every number in every card against the full text of its source, and a person then checks each flag (see [`reviews/`](reviews/)). Mismatches between text and tables, or between papers, are recorded in the notes.
- **Numbers carry their primary source.** When a paper reports a figure from another study, the card names that study, so users cite the original.
- **R packages point to CRAN.** PlackettLuce, gosset, ClimMobTools, climatrends and chirps change over time, so cards record the CRAN version and date checked, and the skill tells the assistant to check the current version before giving code.
- **Peer review is recorded.** Every card has `peer_reviewed: yes` or `no`. Papers in scientific journals are `yes`, because the core team screens every paper before it enters the repository (no predatory journals, trustworthy authors). Preprints, books, reports, guides, briefs, working papers, conference papers and presentations are `no`, and the skill gives them lower weight. A second field, `curated_card`, starts as `no` and turns `yes` once a person has checked the card against its source.
- **Grey literature is labelled.** Guides, reports, briefs, presentations and flyers have their type in the index, and items published on CGSpace have an empty `doi` until their handle is added. Team flyers have no handle and link to their source in `open_copy`.

PDF file names follow the first author and year of each source, for example `angudubo-et-al-2026a.pdf`, and card IDs follow the same pattern, for example `angudubo-2026-guide`. Card and PDF file names are always all lowercase. `scripts/build_index.py` stops with an error if it finds an uppercase letter in a card or PDF name, whether an agent or a person added the file.

## Contribute a card

1. Pick a PDF from `papers-pdf/`, or add one named in lowercase as `firstauthor-et-al-year.pdf` (with a, b, c for several by the same first author and year) and extract its text with `pdftotext -layout file.pdf file.txt`. Drop everything after the reference list and keep figure and table captions.
2. Copy `TEMPLATE.md` to `papers/<id>.md`, with the id as `firstauthor-year-journalabbrev`, for example `vanetten-2019-pnas`.
3. Draft the card. Giving Claude the extracted text and the template works well. Ask for the summary in its own words.
4. Verify every number against the PDF and fill the primary-source column. For R packages, record the current CRAN version in `software`.
5. Add a stable open copy. Publisher pages often block automated reading, so prefer PMC or an institutional repository such as CGSpace. If there is no DOI, leave `doi` empty and add the CGSpace handle when it exists.
6. Cross-check against existing cards, note any disagreement in both, and add `relations` to the cards this one builds on, reviews, reuses or cites for a number.
7. Add the card's ID to the `Led` or `Also on` column of any author already in `people.md`. If the person who led the work is not listed, add a row with `pending` consent.
8. Run `python scripts/build_index.py`. It places the card in the topic map of `SKILL.md` by matching its keywords against the topics and crops listed in the script, and stops if the card fits no topic. Then either add a keyword a user would search for, or add a pattern or a new topic to `TOPICS` in the script. It also warns when `SKILL.md` passes its 20 KB budget.
9. Open a pull request. The GitHub Action rebuilds the index and version again when it is merged.

Writing rules for cards are plain, assertive prose in concise paragraphs, no pasted text from the papers, no em-dashes, a `gist` under 30 words, and `keywords` written as a user would search.

## Packaging

The skill must stay light because it travels between users. The GitHub Action builds the package on every change and publishes it as the [latest release](https://github.com/AgrDataSci/tricot-knowledge-base/releases/latest), so there is usually no need to package it by hand. To build it locally, package only what Claude needs.

```bash
python scripts/build_index.py
mkdir -p build/tricot-knowledge-base
cp -r SKILL.md index.md INSTALL.md people.md index.json AGENTS.md papers build/tricot-knowledge-base/
cd build && zip -r ../tricot-knowledge-base.zip tricot-knowledge-base
```

`papers-pdf/`, `tests/` and `scripts/` stay in the repository and out of the skill. The packaged skill is about 1.1 MB unzipped and 380 KB zipped.

## Cite

To cite the knowledge base, use [`CITATION.cff`](CITATION.cff).

> de Sousa K, Youngberg B, Chase R, Laporte MA (2026). Evidence base on product testing with users in agriculture. An AI-ready synthesis of the literature. Version 1.0.0. Zenodo. https://doi.org/10.5281/zenodo.25207171

Cite the original papers for any finding you use.

A short software paper describing the knowledge base, its verification and its use with AI assistants is in [`docs/paper.pdf`](docs/paper.pdf). [`docs/`](docs/) also holds a working paper for CGSpace on the CGIAR Digital Transformation Accelerator, and [`CHANGELOG.md`](CHANGELOG.md) records each release.

Each release is archived on Zenodo with its own DOI. The concept DOI [10.5281/zenodo.25207171](https://doi.org/10.5281/zenodo.25207171) always resolves to the latest version. The archive holds everything except the source PDFs, which stay in this repository under their original licences.

## License

Paper cards and documentation are released under [CC BY 4.0](LICENSE), with rights held by the International Plant Genetic Resources Institute (Bioversity International). The PDFs in `papers-pdf/` keep their original licenses, listed in [`papers-pdf/LICENSES.md`](papers-pdf/LICENSES.md). Three papers are CC BY-NC-ND and are shared unmodified for non-commercial use.


