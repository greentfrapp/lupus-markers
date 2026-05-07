# Phase 3 — In-silico validation on public transcriptomics

## Goal

The phase-2 ranking is built from reported effect sizes that vary in
study quality, sample size, and centre. Before binding the device
side of the project to a specific panel, independently re-derive the
SLE-vs-control and (where possible) SLEDAI-correlation signal for the
mRNA-mappable top-ranked markers using public transcriptomics — GEO
SLE PBMC series. This is a sanity check against headline-only and
publication-bias artefacts (notably Liu 2024 NLR AUC 0.96 and the
Rodero 2020 IFNPS r ≈ 0.45 figures already flagged `[UNVERIFIED]` in
LANDSCAPE).

## Success criteria

- For ≥5 mRNA-mappable top-ranked markers from `corpus/ranked_markers.csv`
  (e.g. CXCL10, MX1, IFI27 / IFI44 IFN module, BAFF/TNFSF13B, MCP-1/CCL2),
  re-derive SLE-vs-healthy effect size on at least two independent
  GEO series (e.g. GSE39088 and GSE49454).
- Output `notes/insilico_validation.md` with a per-marker table:
  reported effect (from corpus), re-derived effect (from GEO),
  agreement category (concordant / weaker / null / opposite-sign).
- ≥80% of re-derived effects are at minimum the same sign as the
  literature value, OR any disagreements are explicitly flagged and
  the affected markers down-weighted in a revised top-10.
- Analysis is reproducible: a single script under `src/insilico/` runs
  end-to-end from raw GEO download to per-marker effect estimates,
  with seeds fixed.

## Tasks

- [x] Task: Pick at least two GEO SLE PBMC transcriptomic series
      from those LANDSCAPE §4a names (GSE39088, GSE49454) plus one
      more located via GEO query for terms `("systemic lupus
      erythematosus" OR "SLE") AND PBMC AND (microarray OR RNA-seq)`.
      Confirm each series has SLE/control labels and, ideally, a
      SLEDAI annotation in the sample metadata. Done when chosen
      series are listed in `notes/insilico_validation.md` with
      sample counts and label availability.
- [x] Task: Build a download + normalisation pipeline at
      `src/insilico/load_geo.py` (GEOparse for microarray, recount3
      or direct SRA-derived counts for RNA-seq), producing a
      consistent expression matrix per series. Done when the pipeline
      reproducibly emits matrices with SLE/control labels for all
      chosen series.
- [x] Task: Compute per-marker effect sizes (log2 fold-change SLE vs
      healthy, plus Spearman r vs SLEDAI where labelled) for the
      mRNA-mappable subset of the top-10 ranked markers. Compare to
      the LANDSCAPE / corpus values; populate the per-marker
      agreement table.
- [x] Task: If any literature claim fails the in-silico check
      (opposite sign, or null in both series), open an item in
      `notes/scoring_rationale.md` describing the discrepancy and
      revise `corpus/ranked_markers.csv` accordingly. Done when
      the ranking either survives unchanged or has been revised with
      explicit rationale.

## References

```references
[
  {
    "title": "Using the circulating proteome to assess type I interferon activity in systemic lupus erythematosus",
    "url": "https://www.nature.com/articles/s41598-020-60563-9",
    "authors": "Rodero et al.",
    "year": 2020,
    "venue": "Scientific Reports"
  },
  {
    "title": "A potential biomarker of disease activity in systemic lupus erythematosus, systemic immune-inflammation index",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11095327/",
    "authors": "Akdogan and Melikoglu",
    "year": 2024,
    "venue": "Northern Clinics of Istanbul"
  },
  {
    "title": "Interferon-Inducible Protein 10 and Disease Activity in Systemic Lupus Erythematosus and Lupus Nephritis: A Systematic Review and Meta-Analysis",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6801540/",
    "authors": "Lee et al.",
    "year": 2019,
    "venue": "Cells"
  },
  {
    "title": "NCBI Gene Expression Omnibus",
    "url": "https://www.ncbi.nlm.nih.gov/geo/",
    "authors": "NCBI",
    "year": 2024,
    "venue": "NCBI"
  }
]
```
