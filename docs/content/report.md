# Published evidence for product advancement decisions

## Key highlights

- **Seventy-two verified cards.** The knowledge base distils the open literature on tricot and on testing products with farmers and consumers into 72 cards, 61 on the tricot team's own work and 11 on external work curated to reduce team bias. Fifty-three cover peer-reviewed sources, and a person checked every card against its source.
- **Rules for responsible use.** The assistant separates direct evidence, indirect evidence, inference and gaps. It keeps candidate advancement, variety release and official acceptance of tricot data apart, weighs peer-reviewed sources first, credits the people behind each finding and suggests contacts only with their consent.
- **Evidence that connects.** Seventy-eight typed links trace how papers build on, reuse or disagree with each other, and the cards name the data and code behind each finding, so an assistant can move from a finding to the trials and the analysis.
- **Piloted through an AI assistant.** Asked by a bean breeding team how to size a tricot trial for advancement, what it costs and whether the release committee will accept it, the assistant gave planning defaults with their limits, a costed Ugandan case and a plain statement that no record in the knowledge base shows a committee accepting farmer rankings.

## Background

Late-stage variety testing now happens with the people who will grow, sell and eat the varieties. Since the first proposal in 2011, the tricot approach has reached about 150,000 farmer-managed plots across the Global South (de Sousa et al. 2024). In tricot each farmer grows three varieties drawn from a larger set and ranks them, and the rankings of many farmers combine into one ranking of all varieties. tricot stands for triadic comparison of technology options. Fifteen years of this work have answered practical questions for breeding teams, such as how many farms a trial needs, what it costs, whether farmer rankings agree with measured yield, which traits drive preference and who should host trials.

The answers sit in dozens of research articles, guides, reports, briefs and presentations, written for readers who already know where to look. AI assistants could bring them to any breeding team at the moment of a decision. Without curated sources, though, an assistant invents papers, quotes a number from the wrong study or turns one crop and country into a general rule. When the answer shapes which varieties advance, these errors cost money and trust.

## Objective

This paper describes tricot-knowledge-base, the evidence layer of maniva (de Sousa et al. 2026a), and reports Deliverable 5 of the package AI Phenotyping Recommender for Late-Stage Breeding of the CGIAR Digital Transformation Accelerator, standardised operational guidelines for responsible use of AI breeding tools and for product advancement. It sets out what the knowledge base holds, the rules an assistant follows when it uses it, a pilot with a breeding question and where the repository lives.

## What the knowledge base holds

The knowledge base holds one card for each source (de Sousa et al. 2026b). Each card gives the questions the source answers, a summary in the team's own words, the methods in brief, the limitations the authors state, a table of key numbers with their primary sources, and notes where papers disagree. A field named `not_established` lists the claims a source is likely to be stretched to but does not support. The metadata give the DOI or CGSpace handle, an open copy, the licence, the data and code behind the source, the crops and regions, and whether the source is peer-reviewed.

Most cards cover work published from 2023 on, as tricot moved from pilots into breeding programmes (Figure 1). The topic map spans 16 question areas, led by gender and farmer segments, ranking analysis and trait preferences (Figure 2). The costs of on-farm testing, the use of tricot data in variety release and the quality of farmer-measured yield each have their own area.

![Cards by year of the source](output/figures/fig-cards-by-year.png)

*Figure 1. Cards by year of the source, for the tricot team's own work and for external work curated by the core team. The one external card before 2011 is from 1992. Drawn by `docs/script/kb-figures.py` from `index.json`.*

![Cards by question area](output/figures/fig-cards-by-topic.png)

*Figure 2. Cards listed under each question area of the topic map in `SKILL.md`. A card can sit in several areas, so the bars add up to more than 72. Drawn by `docs/script/kb-figures.py`.*

### Verification

A script checks every card against the text of its source, confirming the DOI, title, author surnames and every number in the card body. A flag marks a place to look, since a number can be rounded, derived or read from a figure. A person then checked each card, resolved its flags and recorded the changes in the review files of the repository. All 72 cards carry `curated_card: yes`.

## Rules for responsible use

The rules sit in `SKILL.md` and `people.md`, the files any assistant reads first. They are the operational guidelines of this layer, and they hold whichever assistant the user prefers.

| Rule | What the assistant does |
|---|---|
| Evidence boundaries | Separates direct evidence, indirect evidence, methodological inference and evidence gaps, and keeps each study's crop, country, sample and design when it transfers a finding |
| No universal numbers | Never presents a study-specific sample size or correlation as a design rule for every trial |
| Advancement is not release | Keeps trial participation, candidate advancement, release supported by tricot evidence, official acceptance of tricot data and formal recognition of tricot apart, and asks for primary institutional records before any regulatory claim |
| Measured is not ranked | Separates measured, farmer-estimated and model-predicted yield from preference rankings |
| Peer review first | Gives peer-reviewed cards more weight and says when a claim rests only on guides, reports or preprints |
| Team and external work | Uses external cards as independent context, reports disagreement with the team's view fairly and never presents external authors as tricot users |
| Credit and consent | Credits the people who led each piece of work, suggests a contact only with recorded consent and through an institutional channel, and never shares personal contact details or photos |
| Say where it stops | States plainly when the knowledge base does not answer a question, and labels anything from outside it |

*Table 1. The rules an assistant follows when it answers from the knowledge base.*

These rules turn a literature collection into guidance for product advancement. A breeding team gets the evidence behind a decision together with its limits, and the people whose work underpins it get credit.

## How an AI assistant uses the knowledge base

A user pastes the link of maniva into Claude or ChatGPT and asks a question in their own words. No installation is needed. The routing skill of maniva sends evidence questions to this layer.

1. **Route.** The topic map in `SKILL.md` points to the two to five cards a question needs.
2. **Read.** The assistant opens those cards and follows their links to related papers, and reads `people.md` before it credits anyone.
3. **Answer.** It synthesises across the cards, cites the primary source of each number, weighs peer review and keeps the evidence boundaries.
4. **Hand over.** Where the user wants to go further, it points to the data in tricot-data and the methods in tricot-analysis-workflows (de Sousa et al. 2026c), and offers once to install the knowledge base so the link is not needed again.

The live repository always advertises its current version. An installed copy compares its version with the live one once per conversation and fetches only what changed.

## Pilot, a bean advancement question

We asked the knowledge base the kind of question a national bean breeding programme asks before a season of late-stage testing.

### The exchange

The assistant was Claude, on 14 December 2026, reading the repository at version 1.0.0 (skill content version `29648da386b3`). We wrote the breeder's question for this paper and shortened the answer. Every claim in the answer comes from the cards it names.

> **Breeder.** Our bean programme in Uganda will run tricot next season to decide which late-stage lines to advance. How many farms and entries do we need, what will it cost, and will the variety release committee accept farmer rankings? https://github.com/AgrDataSci/maniva
>
> **Assistant.** This is an evidence question, so I answer from the tricot knowledge base.
>
> **Trial size.** The tricot handbook by Rachel Chase and colleagues (Chase et al. 2026, not peer-reviewed) gives 8 to 12 entries and 100 to 200 farms as planning defaults, aiming for about 30 replicates per entry, and notes that rankings need about twice the replicates of measurements for the same power. The peer-reviewed retrospective by de Sousa et al. (2024) gives a rule of thumb of about 12 entries across about 150 farms, about 37 readings per entry, enough to detect a large difference (Cohen's d of 0.8). These are planning defaults, not a requirement for your trial. Smaller differences between your lines need more farms.
>
> **Cost.** The closest case is NARO's common bean tricot of 2025, costed by Stephen Angudubo and colleagues (Angudubo et al. 2026, case study report). With 120 farmers and 24 varieties, the marginal cost was USD 92 per farmer, mostly field labour and transport. Modelled scenarios that hand routine fieldwork to field agents and cluster training bring it to about USD 47. Fixed costs such as trial preparation are not included, and the savings are modelled, not measured.
>
> **Release committee.** The knowledge base holds no record of a Ugandan release committee accepting tricot rankings, so this is an evidence gap. Check the committee's official guidelines. de Sousa et al. (2024) note that release authorities still want absolute yields, not ranks. Measured yield can come from farmers, since in Tanzania their tin-volume estimates of bean yield agreed closely with technician measures (r = 0.96, Nabateregga et al. 2025, peer-reviewed). That is indirect evidence for Uganda, and the paper does not establish that a release committee accepts farmer-measured yield. In Nigeria, a cowpea variety was released in 2022 with tricot data as on-farm evidence (de Sousa et al. 2024). An independent outcome study (Howland et al. 2025, external, not peer-reviewed) found breeding programmes using tricot data for variety decisions in four countries including Uganda, but the share reporting tricot protocols in official guidelines is self-reported.
>
> **What this cannot show.** The knowledge base informs the design and the case for your committee. It does not show how your lines will perform, which needs your trial data and the analysis workflows.

### What the breeding team gets

The pilot gives three inputs to the planning of an advancement trial. A trial size with its source and its limits, not a single number presented as a rule. A costed case from the same crop and country, with the cost drivers to work on. And a clear line between what the evidence shows about release and what the team must still confirm with its own committee. The answer named the people behind each finding and kept the peer-reviewed sources apart from the guides and reports.

## Why it matters

Breeding teams, and the AI assistants they use, get the published record of on-farm product testing with the judgement of the people who built it, in plain language and with its limits. An assistant that follows these rules does not turn a planning default into a requirement, a research article into regulatory approval or one country's result into a general rule. That is what responsible use of an AI breeding tool means in practice.

The knowledge base also ties the layers of maniva together. A finding points to the trials behind it in tricot-data (de Sousa et al. 2025), to the methods in tricot-analysis-workflows and to the weather from environment-data (Youngberg and de Sousa 2026), so a team can move from what the literature says to what its own data show.

## Limitations

The knowledge base is a curated synthesis, not a systematic review. Most cards cover work produced by or with the tricot team, and the external cards add context without covering the wider literature, so a topic absent from the knowledge base may still be covered elsewhere. The summaries are checked against their sources but remain the team's interpretation, and users should cite the original papers. The knowledge base informs decisions about products but does not make them. Answers depend on the assistant following the rules, which the evaluations in the repository test but cannot guarantee, and the adversarial evaluation has not yet been run across assistants on this version.

## Upcoming efforts

- **Benchmark across assistants.** Answers with and without the knowledge base, across assistants and models, scored on accuracy, provenance, scope and consent.
- **Wider external literature.** More external cards on participatory breeding, on-farm experimentation and consumer research, to keep the evidence balanced.
- **Ontologies.** Card keywords linked to AGROVOC and traits to the Crop Ontology, so the evidence joins the trial data on shared terms.
- **Regulatory records.** Primary records of release committees that accepted on-farm evidence, where partners agree to share them.
- **Fewer tokens per answer.** Lighter instructions and smaller files, so assistants answer faster and at lower cost.

## Data and code availability

The knowledge base, its scripts, review records and evaluations are at <https://github.com/AgrDataSci/tricot-knowledge-base> under CC BY 4.0, with version 1.0.0 archived on Zenodo (https://doi.org/10.5281/zenodo.25207171). The source documents stay on GitHub under their original licences, listed in `papers-pdf/LICENSES.md`, and are left out of the Zenodo deposit. `docs/script/kb-figures.py` draws the figures from `index.json` and `SKILL.md` and writes the numbers behind them to `docs/output/figure-data/`. No personal data are included.

## References

- Angudubo S, Benavente G, van Etten J, Mugisa I. 2026. Insights into the costing of on-farm testing. A case study of common bean tricot trials by the National Agricultural Research Organization (NARO). Alliance of Bioversity International and CIAT. https://hdl.handle.net/10568/183339
- Chase R, de Sousa K, Laporte M-A, et al. 2026. Product testing with users in agriculture and food. Decentralized on-farm evaluation, breeding product validation, consumer testing and other applications using the tricot approach. Bioversity International. https://doi.org/10.5281/zenodo.20042955
- de Sousa K, van Etten J, Manners R, et al. 2024. The tricot approach. An agile framework for decentralized on-farm testing supported by citizen science. A retrospective. Agronomy for Sustainable Development 44, 8. https://doi.org/10.1007/s13593-023-00937-1
- de Sousa K, Laporte M-A, Abate L, Abdulmalik RO, Abidin E, et al. 2025. Global multi-crop agricultural trial data supported by citizen science. tricot-data. Zenodo. https://doi.org/10.5281/zenodo.17112491
- de Sousa K, Laporte M-A, Youngberg B, Cremaschi A, Chase R, Rouard M, Guignon V, van Etten J. 2026a. maniva. An open commons for agricultural research. Version 1.0.0. Zenodo. https://doi.org/10.5281/zenodo.24011051
- de Sousa K, Youngberg B, Chase R, Laporte M-A. 2026b. Evidence base on product testing with users in agriculture. An AI-ready synthesis of the literature. Version 1.0.0. Zenodo. https://doi.org/10.5281/zenodo.25207171
- de Sousa K, Youngberg B, van Heerwaarden J, Dorado-Betancourt H, van Etten J. 2026c. Analytical workflows for product testing with users in agriculture. From rankings and measurements to breeding and product decisions. Version 0.1.0. Zenodo. https://doi.org/10.5281/zenodo.25201215
- Howland F, Quintero Cano K, Caleño E, Moreno M. 2025. 1000FARMS. Scaling the use of tricot data for breeding decisions. An outcome study. Bioversity International and CIAT. https://hdl.handle.net/10568/181675
- Nabateregga M, Dorado-Betancourt H, Solberg SØ, van Etten J, van Heerwaarden J, Gregory T, de Sousa K. 2025. Accuracy of farmer-generated yield estimations of common bean in decentralised on-farm trials in sub-Saharan Africa. European Journal of Agronomy. https://doi.org/10.1016/j.eja.2025.127730
- Youngberg B, de Sousa K. 2026. Environmental data access for research. AI-ready tools for weather, soil and elevation. Version 0.1.0. Zenodo. https://doi.org/10.5281/zenodo.25092615
