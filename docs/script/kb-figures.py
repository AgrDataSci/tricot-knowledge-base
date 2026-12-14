"""Draws the two figures of the working paper from the files of the knowledge base.

Run from the root of the repository with `python3 docs/script/kb-figures.py`.
It reads index.json (year and source of every card) and the topic map of SKILL.md
(the cards listed under each question area), and writes the figures to
docs/output/figures/ and the numbers behind them to docs/output/figure-data/.
Needs matplotlib.
"""
import collections
import csv
import json
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "output"
TEAM, EXTERNAL = "#1b9e77", "#d95f02"  # ColorBrewer Dark2 by role, as across maniva

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 8,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlelocation": "left", "legend.frameon": False,
    "savefig.dpi": 400, "savefig.bbox": "tight", "pdf.fonttype": 42,
})


def cards_by_year():
    papers = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))["papers"]
    count = collections.Counter()
    for p in papers:
        year = int(p["year"])
        label = "before 2011" if year < 2011 else str(year)
        count[(label, p["source"])] += 1
    labels = ["before 2011"] + [str(y) for y in range(2011, max(int(p["year"]) for p in papers) + 1)]
    rows = [(lab, count[(lab, "team")], count[(lab, "external")]) for lab in labels]
    return rows, len(papers)


def cards_by_topic():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    block = skill[skill.index("### By question"):skill.index("### By crop")]
    rows = []
    for m in re.finditer(r"- \*\*(.+?)\.\*\* (.+)", block):
        rows.append((m.group(1), len([c for c in m.group(2).split(",") if c.strip()])))
    return sorted(rows, key=lambda r: r[1])


def draw_years():
    rows, total = cards_by_year()
    labels = [r[0] for r in rows]
    team = [r[1] for r in rows]
    ext = [r[2] for r in rows]
    x = range(len(labels))
    fig, ax = plt.subplots(figsize=(4.4, 2.4))
    ax.bar(x, team, color=TEAM, width=0.75, label="tricot team")
    ax.bar(x, ext, bottom=team, color="white", edgecolor=EXTERNAL, hatch="////",
           linewidth=0.8, width=0.75, label="external, curated")
    ax.set_xticks(list(x))
    ax.set_xticklabels(["<2011" if l == "before 2011" else "'" + l[2:] for l in labels])
    ax.set_ylabel("Cards")
    ax.set_xlabel("Year of the source")
    recent = sum(t + e for (lab, t, e) in rows if lab != "before 2011" and int(lab) >= 2023)
    ax.set_title(f"{recent} of {total} cards cover work from 2023 on")
    ax.legend(loc="upper left", handlelength=1.2)
    ax.margins(x=0.02)
    ax.set_ylim(0, max(t + e for _, t, e in rows) + 1)
    return fig, rows


def draw_topics():
    rows = cards_by_topic()
    fig, ax = plt.subplots(figsize=(3.6, 3.4))
    y = range(len(rows))
    ax.barh(list(y), [r[1] for r in rows], color=TEAM, height=0.7)
    ax.set_yticks(list(y))
    ax.set_yticklabels([r[0] for r in rows])
    for i, r in enumerate(rows):
        ax.text(r[1] + 0.3, i, str(r[1]), va="center", fontsize=7)
    ax.set_xlabel("Cards in the topic map (a card can sit in several areas)")
    ax.set_xlim(0, max(r[1] for r in rows) + 3)
    ax.set_title("Gender, ranking analysis and trait\npreferences hold the most cards")
    return fig, rows


def main():
    (OUT / "figures").mkdir(parents=True, exist_ok=True)
    (OUT / "figure-data").mkdir(parents=True, exist_ok=True)
    fig, rows = draw_years()
    fig.savefig(OUT / "figures" / "fig-cards-by-year.png")
    with open(OUT / "figure-data" / "fig-cards-by-year.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "team_cards", "external_cards"])
        w.writerows(rows)
    fig, rows = draw_topics()
    fig.savefig(OUT / "figures" / "fig-cards-by-topic.png")
    with open(OUT / "figure-data" / "fig-cards-by-topic.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["question_area", "cards"])
        w.writerows(rows[::-1])


if __name__ == "__main__":
    main()
