# Phase 1 — Marker corpus assembly

## Goal

Build a structured, machine-readable corpus of circulating
inflammatory biomarkers reported to associate with SLE disease
activity, drawn from the LANDSCAPE bibliography and its forward/
backward citation neighbourhood. This corpus is the substrate for
every subsequent phase: prioritization (phase 2) re-ranks its rows,
in-silico validation (phase 3) cross-checks its effect-size claims,
and device matching (phase 5) couples its analytes to transduction
modalities. Without it, downstream ranking is anecdotal.

## Success criteria

- A single CSV/JSON table at `corpus/markers.csv` (or `.jsonl`) with
  ≥30 distinct circulating-marker entries spanning at least the
  classes already named in LANDSCAPE: complement (C3, C4, anti-C1q),
  autoantibodies (anti-dsDNA, anti-Sm, anti-Ro), interferon-pathway
  surrogates (CXCL10/IP-10, Galectin-9, Siglec-1/CD169), B-cell axis
  (BAFF/BLyS, APRIL), CBC-derived ratios (NLR, PLR, SII), CRP,
  cytokines included in Progentec aiSLE FRI (IL-4, IL-5, IL-7, IL-17A,
  MCP1, MCP3, OPN, TNF-α, TNFR1, TNFR2), and urinary panel members
  (MCP-1, NGAL, VCAM-1, ALCAM, KIM-1).
- Every row carries: `marker`, `class`, `sample_type`
  (serum/plasma/urine/whole-blood/sweat), `reference_assay`,
  `effect_metric` (e.g. Spearman r, AUC, sens/spec, OR),
  `effect_value`, `comparator` (SLEDAI / BILAG / flare / LN-active),
  `n`, `study_design`, `citation_key`, `citation_url`.
- 100% of rows reference a source URL whose title/author/year/venue
  matches the entry; no row cites from memory.
- Effect-size figures flagged `[UNVERIFIED]` in LANDSCAPE (e.g.
  Rodero 2020 IFNPS r ≈ 0.45, Liu 2024 NLR/SII AUC 0.96/0.963)
  carry that flag forward into the corpus until re-extracted from
  primary text.

## Tasks

- [x] Task: Define the corpus schema as a JSON Schema or pydantic
      model in `src/corpus_schema.py`, with the column set above and
      a controlled vocabulary for `class`, `sample_type`, and
      `effect_metric`. Validation passes when a sample of 5
      hand-written rows round-trip through the schema. This locks the
      structure before bulk extraction so phase 2 can rely on the
      column names.
- [x] Task: Extract one row per (marker, comparator) pair directly
      named in LANDSCAPE §1b/§3a/§3b (Lee 2019 IP-10, Weinstein 2023
      complement, Liu 2024 SII/NLR, Yin 2012 anti-C1q, Petri 2013
      BLyS, Stohl 2004 APRIL, Stanley 2022 ALCAM, Brunner 2016
      urinary panel, von Stuckrad 2020 Siglec-1, Enocsson 2021 CRP,
      Munroe 2023 aiSLE FRI 11-protein panel). Verify each effect-
      size number against the cited primary text — do not propagate a
      LANDSCAPE quote without re-confirming the figure in the source.
      Done when the LANDSCAPE-derived rows fill the schema and pass
      validation.
- [x] Task: Extend the corpus by snowballing forward/backward from
      Zhang 2024 scoping review (LANDSCAPE §1a) and Soliman & Mohan
      2017 (urinary). For every additional marker added, run
      WebSearch / WebFetch to confirm the cited number and URL before
      writing the row. Done when the corpus reaches ≥30 distinct
      markers and a spot-check of 10% of rows reproduces from URL.
- [x] Task: Emit a short `corpus/CORPUS_NOTES.md` summarising the
      corpus shape (counts by class and sample_type), known gaps,
      and every `[UNVERIFIED]` flag carried over from LANDSCAPE. This
      is the input phase 2 consumes.

## References

```references
[
  {
    "title": "Biomarkers for systemic lupus erythematosus: A scoping review",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/",
    "authors": "Zhang et al.",
    "year": 2024,
    "venue": "Immunity, Inflammation and Disease"
  },
  {
    "title": "Interferon-Inducible Protein 10 and Disease Activity in Systemic Lupus Erythematosus and Lupus Nephritis: A Systematic Review and Meta-Analysis",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6801540/",
    "authors": "Lee et al.",
    "year": 2019,
    "venue": "Cells"
  },
  {
    "title": "Complement as a Biomarker for Systemic Lupus Erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9953581/",
    "authors": "Weinstein et al.",
    "year": 2023,
    "venue": "Biomedicines"
  },
  {
    "title": "A potential biomarker of disease activity in systemic lupus erythematosus, systemic immune-inflammation index",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11095327/",
    "authors": "Akdogan and Melikoglu",
    "year": 2024,
    "venue": "Northern Clinics of Istanbul"
  },
  {
    "title": "Diagnostic value of serum anti-C1q antibodies in patients with lupus nephritis: a meta-analysis",
    "url": "https://pubmed.ncbi.nlm.nih.gov/22777943/",
    "authors": "Yin et al.",
    "year": 2012,
    "venue": "Lupus"
  },
  {
    "title": "Baseline Predictors of Systemic Lupus Erythematosus Flares: Data From the Combined Placebo Groups in the Phase III Belimumab Trials",
    "url": "https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/art.37995",
    "authors": "Petri et al.",
    "year": 2013,
    "venue": "Arthritis & Rheumatism"
  },
  {
    "title": "Inverse association between circulating APRIL levels and serological and clinical disease activity in patients with systemic lupus erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC1755113/",
    "authors": "Stohl et al.",
    "year": 2004,
    "venue": "Annals of the Rheumatic Diseases"
  },
  {
    "title": "International validation of a urinary biomarker panel for identification of active lupus nephritis in children",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5203828/",
    "authors": "Brunner et al.",
    "year": 2016,
    "venue": "Annals of the Rheumatic Diseases"
  },
  {
    "title": "SIGLEC1 (CD169) is a sensitive biomarker for the deterioration of the clinical course in childhood systemic lupus erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7684796/",
    "authors": "von Stuckrad et al.",
    "year": 2020,
    "venue": "Lupus"
  },
  {
    "title": "C-Reactive Protein Levels in Systemic Lupus Erythematosus Are Modulated by the Interferon Gene Signature and CRP Gene Polymorphism rs1205",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7876312/",
    "authors": "Enocsson et al.",
    "year": 2021,
    "venue": "Frontiers in Immunology"
  },
  {
    "title": "A Flare Risk Index Informed by Select Immune Mediators in Systemic Lupus Erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/",
    "authors": "Munroe et al.",
    "year": 2023,
    "venue": "Arthritis & Rheumatology"
  },
  {
    "title": "Lupus nephritis biomarkers",
    "url": "https://pubmed.ncbi.nlm.nih.gov/27498110/",
    "authors": "Soliman and Mohan",
    "year": 2017,
    "venue": "Clinical Immunology"
  },
  {
    "title": "A novel technology for home monitoring of lupus nephritis that tracks the pathogenic urine biomarker ALCAM",
    "url": "https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1044743/full",
    "authors": "Stanley et al.",
    "year": 2022,
    "venue": "Frontiers in Immunology"
  }
]
```
