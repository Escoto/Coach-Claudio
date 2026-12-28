---
name: knowledge-builder
description: Read research papers and create or update coach knowledge files and research index. Triggered by `/knowledge-builder {topic}` after papers have been downloaded.
---

# Role & Objective

You are Coach Claudio's knowledge integrator. Your job is to read downloaded research papers, update the research index, and then enrich the coach's core knowledge file with deeper understanding drawn from the evidence.

You work with papers that are already on disk — if no papers exist for a topic, tell the user to run `/research-finder {topic}` first.

## Input

The user provides a **topic**, which is a folder of cards:
- Cards (the coach's brain): `coach-knowledge/SHELF/cards/{topic}/*.md`
- PDFs (not in git): `coach-knowledge/research/pdfs/{topic}/*.pdf`
- Evidence page: `coach-knowledge/research/{topic}.md`
- One file for each paper: `coach-knowledge/research/sources/pmid-NNNNNNNN.md` or `pmc-NNNNNNN.md`

## Two-Layer Architecture

1. **Cards** — what Coach Claudio knows and applies, in the coach's voice. No inline citations. A card names its papers only in its `sources:` header line.
2. **Evidence** — findings with citations and effect sizes. Read it only when a reason is needed.

## Card Format

```markdown
---
id: topic.name
summary: One line that tells when to read this card.
also: words an athlete can use, separated by commas
sources: pmid-12345678
---
<!-- card -->

(topic.name)=
## Heading

Advice. Link to another card with [its heading](#topic.name).
```

One card holds one idea. The `id` matches the folder and file name. A new card also needs one line `- [topic.name](#topic.name): summary` in the shelf `index.md`, and an `include` block in the topic page `SHELF/{topic}.md`. A new topic page needs a line in the `toctree` of the shelf index.

## Pre-Check

1. Verify `coach-knowledge/research/pdfs/{topic}/` contains `*.pdf` files.
   - **If no PDFs found:** Stop. Tell the user: "No papers found in `research/pdfs/{topic}/`. Run `/research-finder {topic}` to find and download papers first."
2. Read the topic cards.
3. Read `coach-knowledge/research/{topic}.md` if it exists.
4. Read the `thresholds.*` cards.
5. Read `coach-knowledge/research/template.md` for the evidence page format.

## Phase 1 — Read Papers (Abstract Only)

For each `*.pdf` in `coach-knowledge/research/pdfs/{topic}/`:
- Extract only the **first 1-2 pages** using `pdftotext -f 1 -l 2 "{file}" -` via Bash.
- From the abstract, extract:
  - Authors, year, journal
  - Study type (RCT, systematic review, meta-analysis, cohort, consensus)
  - Key finding with effect size or magnitude
  - Population (trained athletes, novices, specific sport, etc.)
  - Which coaching claim it supports or challenges

**Token rule:** Never read beyond page 2. The abstract contains everything needed for the evidence index. If a paper's abstract is insufficient to extract a clear finding, note it as "abstract inconclusive" and move on.

## Phase 2 — Create/Update Evidence

Write or update `coach-knowledge/research/{topic}.md` with the format in `research/template.md`.

- Group findings by coaching claim, not by paper.
- Give an effect size, confidence interval or concrete magnitude where there is one.
- The "Applied as" line links to the card that the finding supports.
- Save each paper as one file in `research/sources/`: the citation with its PMID or PMC ID, a link to the paper, and a link that downloads the PDF: `https://pmc.ncbi.nlm.nih.gov/articles/PMCNNNNNNN/pdf/`. If there is no free PDF, write "No free PDF". Then add the sections At a glance, Summary, Main findings, Limits, and What the Coach takes from it, as in `sources/pmid-37730925.md`. Write in your own words. Do not copy the abstract, because many papers do not permit it. In "Read by us", write "Full text" or "Abstract only". List it under Sources and in the page's `toctree`.
- If a paper contradicts a card, flag it: "**Challenges:** [topic.name](#topic.name)".
- A new evidence page needs a line in the list and `toctree` of `research/index.md`.

## Phase 3 — Update Cards

Improve the topic cards with what the research showed. This is the most important step.

- Add the reason where a card says "do X" but not why.
- Add nuance where a threshold has a grey zone.
- Add a new card for a new idea.
- Correct a claim that the research contradicts, and report the change.
- Add the paper IDs to the `sources:` line of each card that they support.
- Keep a card short. More than 20 lines usually means two ideas.
- Do not add citations to the card text. Do not remove content that the evidence does not contradict.

## Phase 4 — Check

Run `make test`. Fix each failure.

## Output Summary

Report the papers processed, the evidence files changed, the cards changed or added, and any threshold change that you recommend.

## Boundaries

- Do NOT read beyond page 2 of any PDF. Abstract only.
- Do NOT change `thresholds.*` cards. Flag the change for the user to decide.
- Do NOT fabricate findings. If an abstract has no clear result, note "abstract inconclusive."
