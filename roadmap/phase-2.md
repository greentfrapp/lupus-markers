# Phase 2 — Marker prioritization and ranking

## Goal

Rank the phase-1 corpus for the specific use case of *at-home
disease-activity monitoring*. The literature already names many
markers; the open contribution is a defensible prioritization that
weighs effect size against home-measurability, replication, and
orthogonality. This phase produces the first half of the candidate's
deliverable — the ranked marker list — and constrains which analytes
phases 4–5 build a device for.

## Success criteria

- A reproducible scoring script in `src/score_markers.py` ingesting
  `corpus/markers.csv` and emitting `corpus/ranked_markers.csv`,
  re-runnable end-to-end.
- A defended top-10 ranking with each marker's per-criterion
  sub-scores visible (not just a final number).
- Each criterion's weight is justified in `notes/scoring_rationale.md`
  with a citation back to LANDSCAPE evidence (e.g. weighting
  same-day responsiveness over baseline-prognostic gives Siglec-1
  and CXCL10 priority over the IFNGS gene signature, anchored in
  Rose 2021 vs von Stuckrad 2020).
- The ranking is robust: a leave-one-criterion-out sensitivity sweep
  changes ≤2 of the top-5 positions, or the rationale file documents
  exactly which criteria the ordering depends on.

## Tasks

- [ ] Task: Define the criterion set and weights in
      `src/score_markers.py`, at minimum: (a) effect-size strength
      vs SLEDAI / BILAG / flare (Spearman r or AUC, normalised to
      [0,1]); (b) replication count (number of independent cohorts
      reporting the association); (c) sample-type accessibility for a
      home device (urine / sweat / capillary blood > venous);
      (d) dynamic range vs analytical-sensitivity targets in
      LANDSCAPE §3c; (e) orthogonality to complement/anti-dsDNA SOC
      (does it add information beyond C3/C4/anti-dsDNA?);
      (f) therapeutic actionability (does the marker map to an
      approved or trial-stage therapy — e.g. BAFF→belimumab,
      IFN→anifrolumab). Done when the script runs against a
      hand-crafted 5-row toy corpus and produces the expected order.
- [ ] Task: Run the scorer on the phase-1 corpus, then write
      `notes/scoring_rationale.md` walking through the top-10. For
      each, name the dominant criterion and the weakest. Done when
      the rationale explains *why* anti-C1q (Yin 2012, AUC 0.84 for
      LN activity) ranks where it does relative to ALCAM (Stanley
      2022, AUC 0.93 for active LN vs healthy) given that ALCAM has
      the device precedent and anti-C1q does not.
- [ ] Task: Run the leave-one-criterion-out sensitivity sweep and
      append a small table to `notes/scoring_rationale.md` showing
      how the top-5 reorders under each ablation. Done when the
      table is present and any rank instabilities are called out.
- [ ] Task: Emit `corpus/ranked_markers.csv` with columns:
      `rank`, `marker`, `total_score`, plus one column per criterion.
      This is the input phase 5 consumes when matching analytes to
      device modalities.

## References

```references
[
  {
    "title": "The baseline interferon signature predicts disease severity over the subsequent 5 years in systemic lupus erythematosus",
    "url": "https://link.springer.com/article/10.1186/s13075-021-02414-0",
    "authors": "Rose et al.",
    "year": 2021,
    "venue": "Arthritis Research & Therapy"
  },
  {
    "title": "SIGLEC1 (CD169) is a sensitive biomarker for the deterioration of the clinical course in childhood systemic lupus erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7684796/",
    "authors": "von Stuckrad et al.",
    "year": 2020,
    "venue": "Lupus"
  },
  {
    "title": "Diagnostic value of serum anti-C1q antibodies in patients with lupus nephritis: a meta-analysis",
    "url": "https://pubmed.ncbi.nlm.nih.gov/22777943/",
    "authors": "Yin et al.",
    "year": 2012,
    "venue": "Lupus"
  },
  {
    "title": "A novel technology for home monitoring of lupus nephritis that tracks the pathogenic urine biomarker ALCAM",
    "url": "https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1044743/full",
    "authors": "Stanley et al.",
    "year": 2022,
    "venue": "Frontiers in Immunology"
  },
  {
    "title": "Anifrolumab efficacy and safety by type I interferon gene signature and clinical subgroups in patients with SLE: post hoc analysis of pooled data from two phase III trials",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9213795/",
    "authors": "Vital et al.",
    "year": 2022,
    "venue": "Annals of the Rheumatic Diseases"
  },
  {
    "title": "EULAR recommendations for the management of systemic lupus erythematosus: 2023 update",
    "url": "https://ard.eular.org/article/S0003-4967(24)00386-8/fulltext",
    "authors": "Fanouriakis et al.",
    "year": 2024,
    "venue": "Annals of the Rheumatic Diseases"
  }
]
```
