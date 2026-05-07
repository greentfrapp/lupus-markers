# Phase 5 — Panel × device matching and ranked proposals

## Goal

Combine the ranked marker list (`corpus/ranked_markers.csv` from
phase 2, refined by phase 3) with the device-modality catalog
(`corpus/devices.csv` from phase 4) to produce a small ranked set of
concrete *home-device proposals*: each proposal names a panel (1–5
analytes) and a transduction modality, and is benchmarked against
the precedents in LANDSCAPE §3b. This is the candidate's second
deliverable — the ranked set of approaches for an at-home monitoring
device.

## Success criteria

- ≥5 distinct device-plus-panel proposals at `notes/proposals.md`,
  each with: (a) panel composition and rationale; (b) chosen
  modality and rationale; (c) projected analytical envelope vs the
  LANDSCAPE §3c targets (CRP < 1 mg/L resolution, IL-6 LoD ≤ 5 pg/mL,
  CXCL10 LoD ≤ 50 pg/mL, C3 CV < 10% at low end of normal); (d)
  expected discrimination vs the §3b precedents — Stanley 2022 ALCAM
  lateral-flow (AUC 0.93 active LN vs healthy, AUC 0.86 active LN vs
  SLE without active LN), Exagen AVISE Lupus (sens 80% / spec 86% at
  Putterman 2014 cutpoint), Progentec aiSLE FRI (AUC 0.755; max sens
  97% at the −6.4 cutoff and max spec 98% at the +9.0 cutoff of the
  −6.4 to +9.0 score; OR ≈ 5.0),
  OASIS digital classifier (class-wise ROC 0.74 / 0.67 under 10-fold
  CV).
- Each proposal explicitly addresses orthogonality to standard-of-care
  monitoring (C3/C4 + anti-dsDNA + urinalysis) and what additional
  decision the device would inform.
- A ranking column or section orders the proposals by a single
  composite score combining analytical feasibility, expected
  clinical discrimination, regulatory tractability, and cost. The
  ranking criteria and weights are stated; the score is reproducible
  from the inputs.

## Tasks

- [ ] Task: For each candidate panel of 1–5 analytes drawn from the
      top of `corpus/ranked_markers.csv`, enumerate compatible
      modalities from `corpus/devices.csv` (matching `sample_type`
      and `analyte_class`, respecting `at_home_feasible=true`).
      Done when a panel × modality matrix exists at
      `corpus/panel_device_matrix.csv` with one row per feasible pair.
- [ ] Task: For each row, project the analytical envelope:
      will the modality's typical LoD and dynamic range cover the
      analyte's serum/urine concentration range in active vs
      quiescent SLE (LANDSCAPE §3c)? Mark each pair `meets-target`,
      `marginal`, or `fails-target`. Done when every row is scored.
- [ ] Task: For the surviving `meets-target` and `marginal` pairs,
      cluster into ≥5 distinct *proposals* (e.g. urine ALCAM+MCP-1
      lateral-flow extending Stanley 2022; sweat-patch CXCL10
      adapting Tu 2023; multiplex capillary-blood electrochemical
      panel covering BAFF + complement + anti-dsDNA). For each,
      write a one-page proposal in `notes/proposals.md` with the
      benchmark comparison block to LANDSCAPE §3b precedents. Done
      when ≥5 proposals are written and each has explicit benchmark
      numbers, not hand-waving.
- [ ] Task: Rank the proposals using a stated composite score
      (analytical feasibility, projected discrimination vs SOC,
      regulatory tractability via CLIA-waived / OTC pathways, cost
      band). Emit the final ranking as a table at the top of
      `notes/proposals.md`. Done when the ranking is defended with a
      paragraph naming what would have to change to flip the top-2
      positions — i.e. the rationale survives a "what if I disagreed
      with the weights" challenge.

## References

```references
[
  {
    "title": "A novel technology for home monitoring of lupus nephritis that tracks the pathogenic urine biomarker ALCAM",
    "url": "https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1044743/full",
    "authors": "Stanley et al.",
    "year": 2022,
    "venue": "Frontiers in Immunology"
  },
  {
    "title": "The Avise Lupus Test and Cell-bound Complement Activation Products Aid the Diagnosis of Systemic Lupus Erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5101629/",
    "authors": "Putterman et al.",
    "year": 2014,
    "venue": "Clinical and Translational Science"
  },
  {
    "title": "A Flare Risk Index Informed by Select Immune Mediators in Systemic Lupus Erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/",
    "authors": "Munroe et al.",
    "year": 2023,
    "venue": "Arthritis & Rheumatology"
  },
  {
    "title": "Tracking of Systemic Lupus Erythematosus (SLE) Longitudinally Using Biosensor and Patient-Reported Data: A Report on the Fully Decentralized Mobile Study to Measure and Predict Lupus Disease Activity Using Digital Signals—The OASIS Study",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10660535/",
    "authors": "Jupe et al.",
    "year": 2023,
    "venue": "BioTech"
  },
  {
    "title": "A wireless patch for the monitoring of C-reactive protein in sweat",
    "url": "https://www.nature.com/articles/s41551-023-01059-5",
    "authors": "Tu et al.",
    "year": 2023,
    "venue": "Nature Biomedical Engineering"
  },
  {
    "title": "Development and validation of an impedance biosensor for point-of-care detection of vascular cell adhesion molecule-1 toward lupus diagnostics",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5583674/",
    "authors": "Wisniewski et al.",
    "year": 2017,
    "venue": "Future Science OA"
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
