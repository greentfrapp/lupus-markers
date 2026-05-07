# Phase 1 deliverable — SLE marker corpus

This file presents the Phase 1 marker corpus. The canonical machine-readable form is `corpus/markers.jsonl` (and `corpus/markers.csv` for spreadsheet review); this markdown is a regenerable human-facing rendering. To rebuild after corpus changes, run `uv run python src/render_deliverable_phase1.py`.

## Summary

- **50 rows** spanning **46 distinct markers** (Phase 1 success criterion: ≥30).
- **35 primary-source-verified** rows (effect_value confirmed verbatim against the cited URL during Phase 1).
- **15 unverified** rows (figures propagated from Zhang 2024 scoping review without re-extraction; Phase 2 weighting must not bind to these without primary-source confirmation).

Coverage of all marker classes named in the Phase 1 success criterion is complete. See `corpus/CORPUS_NOTES.md` for the discrepancy log against LANDSCAPE.md, the spot-check trail, and known gaps.

## Counts by class and sample type

| Class | Rows |
|---|---:|
| Complement | 3 |
| Autoantibodies | 6 |
| Interferon-pathway surrogates | 4 |
| B-cell axis | 2 |
| Cytokines | 7 |
| Chemokines | 6 |
| Soluble receptors | 5 |
| Adhesion molecules | 4 |
| Tubular-injury markers | 2 |
| Acute-phase reactants | 3 |
| CBC-derived ratios | 3 |
| Other | 5 |

| Sample type | Rows |
|---|---:|
| serum | 19 |
| urine | 14 |
| plasma | 10 |
| whole-blood | 6 |
| pbmc | 1 |

## Markers, by class

Each row gives the marker, sample type, reference assay, comparator (clinical end-point), the verbatim effect size from the cited primary source, sample size, and study design. `(unv.)` flags rows whose effect_value has not been re-extracted from the upstream primary paper in this Phase 1 pass.

### Complement

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| C3 | serum | nephelometry | flare-52wk | Low C3 at baseline: multivariate-significant flare predictor on the modified SFI only (1 of 3 indices) at wk52 | 562 | rct-post-hoc | [petri-2013](https://pubmed.ncbi.nlm.nih.gov/23754628/) |
| C3-C4-anti-dsDNA-fluctuation [serial complement + dsDNA] | serum | nephelometric C3/C4 + anti-dsDNA ELISA, serial | flare-any | Fluctuations in anti-dsDNA or complement levels did NOT predict flare in SACQ-SLE (median SACQ duration 158 wk, 56 of 924 cohort) | 56 | longitudinal-cohort | [steiman-2010](https://pubmed.ncbi.nlm.nih.gov/20595281/) |
| C4 (unv.) | serum | nephelometry | SLEDAI | Standard-of-care SLE activity panel member; serial decline from baseline associates with flare; numeric SLEDAI correlation modest (consensus from review literature) | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |

### Autoantibodies

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| anti-C1q | serum | ELISA (pooled across 25 studies) | LN-active-vs-inactive | sens 0.74 (0.68-0.79), spec 0.77 (0.71-0.82), AUC 0.8378 | 1317 | meta-analysis | [yin-2012](https://pubmed.ncbi.nlm.nih.gov/22777943/) |
| anti-C1q | serum | ELISA (pooled across 25 studies) | LN-vs-non-LN-SLE | sens 0.58 (0.56-0.61), spec 0.75 (0.72-0.77), AUC 0.7941 | 2502 | meta-analysis | [yin-2012](https://pubmed.ncbi.nlm.nih.gov/22777943/) |
| anti-dsDNA | serum | ELISA / CIA | flare-52wk | anti-dsDNA >=200 IU/mL: independent multivariate flare predictor on all 3 indices at wk52 | 562 | rct-post-hoc | [petri-2013](https://pubmed.ncbi.nlm.nih.gov/23754628/) |
| anti-GAPDH (unv.) | serum | ELISA | SLEDAI-2K | Positively correlated with SLEDAI-2K, ESR, IgG, IgM (Zhang 2024 ref [61]) | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |
| anti-Ro/SSA [anti-SSA-52, anti-SSA-60, TRIM21] (unv.) | serum | ELISA / line immunoassay | SLE-vs-healthy | Common SLE autoantibody (~30-40% prevalence); not a strong same-day activity tracker; included in Exagen AVISE panel | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |
| anti-Sm (unv.) | serum | ELISA / line immunoassay | SLE-vs-other-rheumatic | Highly specific for SLE diagnosis (~99% specificity) but only 25-30% sensitivity; weak activity tracker (LANDSCAPE Exagen panel context) | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |

### Interferon-pathway surrogates

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| EPSTI1 (unv.) | pbmc | RT-qPCR | SLEDAI | Positively associated with SLE disease activity (Zhang 2024 ref [67]) | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |
| Galectin-9 [LGALS9] | serum | ELISA (R&D Systems) | SLEDAI-2K | r=0.47 (moderate positive correlation with SLEDAI-2K) | 89 | cross-sectional | [matsuoka-2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC6984724/) |
| MX2 [MX dynamin-like GTPase 2] (unv.) | whole-blood | RT-qPCR | SLEDAI | Positively correlated with disease severity and SLEDAI (Zhang 2024 ref [41]) | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |
| Siglec-1 [CD169, SIGLEC1] | whole-blood | flow cytometry, QuantiBRITE PE quantitative; CD14+ monocytes | SLEDAI-2K | Static SLEDAI-2K corr betaST=0.40, p<0.0001; Delta-SIGLEC1 corr Delta-SLEDAI betaST=0.28, p=0.001; AUC 0.74 for predicting SLEDAI-worsening >=2 | 27 | longitudinal-cohort | [vonstuckrad-2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7684796/) |

### B-cell axis

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| APRIL [TNFSF13] | serum | ELISA | SLEDAI | APRIL inversely correlated with SLEDAI and anti-dsDNA titres (longitudinal, n=68, median follow-up 369 days) | 68 | longitudinal-cohort | [stohl-2004](https://pmc.ncbi.nlm.nih.gov/articles/PMC1755113/) |
| BLyS [BAFF, TNFSF13B] | serum | ELISA | flare-52wk | BLyS >=2 ng/mL: univariate flare predictor on all 3 indices at wk24/52; multivariate-significant on 2 of 3 indices at wk52 (mSFI; new BILAG-A or 2 BILAG-B) | 562 | rct-post-hoc | [petri-2013](https://pubmed.ncbi.nlm.nih.gov/23754628/) |

### Cytokines

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| aiSLE-FRI-11 [Progentec FRI, FRI-11] | plasma | Luminex multiplex (OPN, TNFRI, TNFRII, BLyS, MCP-1, IFN-gamma, MIG/CXCL9, IL-6, IL-10, IL-17A, CRP) | flare-12wk | AUC 0.755 (95% CI 0.660-0.849), p<0.0001; OR ~5.0 at zero cutoff; max sens 97% at -6.4 cutoff (NPV 94%); max spec 98% at +9.0 cutoff (PPV 88%) | 106 | case-control | [munroe-2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/) |
| IFN-gamma [IFNG] | plasma | Luminex (Munroe FRI-11 component) | flare-12wk | FRI-11 component; panel AUC 0.755 | 106 | case-control | [munroe-2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/) |
| IL-10 | plasma | Luminex (Munroe FRI-11 component) | flare-12wk | FRI-11 component; panel AUC 0.755 | 106 | case-control | [munroe-2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/) |
| IL-17A | plasma | Luminex (Munroe FRI-11 component) | flare-12wk | FRI-11 component; panel AUC 0.755 | 106 | case-control | [munroe-2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/) |
| IL-6 | plasma | Luminex (Munroe FRI-11 component) | flare-12wk | FRI-11 component; panel AUC 0.755 | 106 | case-control | [munroe-2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/) |
| OPN [osteopontin, SPP1] | plasma | Luminex (Munroe FRI-11 component) | flare-12wk | Selected as one of 11 pre-flare-altered mediators in FRI-11 (panel AUC 0.755) | 106 | case-control | [munroe-2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/) |
| TNF-alpha [TNF] (unv.) | serum | ELISA | SLE-vs-healthy | AUC 0.716 (acute cutaneous lupus) - Zhang 2024 ref [77] | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |

### Chemokines

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| CXCL10 [IP-10] | serum | ELISA (pooled across 7 studies) | SLEDAI | r=0.29 (95% CI 0.22-0.35), 7 studies, 802 patients | 802 | meta-analysis | [lee-2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6801540/) |
| CXCL10 [IP-10] | urine | ELISA (pooled across 3 studies) | renal-SLEDAI | r=0.29 (95% CI 0.05-0.50), 3 studies, 236 patients | 236 | meta-analysis | [lee-2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6801540/) |
| MCP-1 [CCL2] | plasma | Luminex (Munroe FRI-11 component) | flare-12wk | FRI-11 component; panel AUC 0.755 | 106 | case-control | [munroe-2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/) |
| MIG [CXCL9] | plasma | Luminex (Munroe FRI-11 component) | flare-12wk | FRI-11 component; panel AUC 0.755 | 106 | case-control | [munroe-2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/) |
| uMCP-1 [urinary CCL2] | urine | ELISA (R&D Systems), creatinine-normalized | LN-active-vs-inactive | AUC 0.82 single-marker for high biopsy activity index (BAI >= 7); n=76 with kidney biopsy (26 pediatric / 50 adult) | 76 | cross-sectional | [brunner-2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3381849/) |
| uPF4 [urinary platelet factor 4, CXCL4] | urine | ELISA (R&D Systems), creatinine-normalized | LN-active-vs-inactive | AUC 0.78 (active renal vs active non-renal SLE); component of best-2-marker panel ALCAM+PF4 (AUC 0.71 demographic-adjusted) | 109 | cross-sectional | [soliman-2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9204340/) |

### Soluble receptors

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| sCD137 [soluble 4-1BB, soluble TNFRSF9] (unv.) | serum | ELISA | SLEDAI | Positively correlated with CD4+CD137+ activated T-cell frequency (Zhang 2024 ref [56]) | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |
| sPD-1 [soluble programmed death-1] (unv.) | serum | ELISA | SLEDAI | Negatively correlated with SLE disease activity (Zhang 2024 ref [57]) | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |
| TNFRI [TNFRSF1A, soluble TNF receptor 1] | plasma | Luminex (Munroe FRI-11 component) | flare-12wk | FRI-11 component; panel AUC 0.755 | 106 | case-control | [munroe-2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/) |
| TNFRII [TNFRSF1B, soluble TNF receptor 2] | plasma | Luminex (Munroe FRI-11 component) | flare-12wk | FRI-11 component; panel AUC 0.755 | 106 | case-control | [munroe-2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/) |
| usCD163 [urinary soluble CD163] (unv.) | urine | ELISA | LN-active-vs-inactive | Significantly elevated in active LN (Zhang 2024 ref [70]) | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |

### Adhesion molecules

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| ALCAM [CD166] | urine | smartphone-read persistent-luminescent lateral-flow (20 uL urine, 35 min) | LN-active-vs-healthy | AUC 0.93 (un-normalized uALCAM); 0.91 (HVEM-normalized) | 60 | cross-sectional | [stanley-2022](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1044743/full) |
| ALCAM [CD166] | urine | smartphone-read persistent-luminescent lateral-flow | LN-vs-non-LN-SLE | AUC 0.86 (un-normalized); 0.76 (HVEM-normalized) | 107 | cross-sectional | [stanley-2022](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1044743/full) |
| ALCAM [CD166] | urine | ELISA (R&D Systems), creatinine-normalized | LN-vs-non-LN-SLE | AUC 0.83 (active renal vs active non-renal SLE); 0.75 (active vs inactive SLE) | 109 | cross-sectional | [soliman-2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9204340/) |
| uVCAM-1 [urinary CD106] | urine | ELISA (R&D Systems), creatinine-normalized | LN-active-vs-inactive | AUC 0.88 (active renal vs active non-renal SLE); 0.81 (active vs inactive SLE); sens/spec 78-92% range | 109 | cross-sectional | [soliman-2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9204340/) |

### Tubular-injury markers

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| uKIM-1 [urinary HAVCR1] | urine | ELISA, creatinine-normalized | LN-active-vs-inactive | AUC 0.76 (95% CI 0.66-0.86) active vs inactive LN; AUC 0.69 (95% CI 0.56-0.81) proliferative vs membranous LN | 154 | cross-sectional | [yu-2020](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0240942) |
| uNGAL [urinary lipocalin-2, LCN2] | urine | custom ELISA, creatinine-normalized | LN-active-vs-inactive | AUC 0.78 (95% CI 0.65-0.92) for treatment-response prediction; sens 81.4 / spec 83.3 at 1964.58 ng/mL cutoff. NULL for activity-vs-inactivity in n=76 biopsy cohort (Brunner 2012); positive only as part of NGAL+GFR+MCP-1 chronicity panel AUC 0.83. | 154 | cross-sectional | [yu-2020](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0240942) |

### Acute-phase reactants

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| CRP | serum | high-sensitivity nephelometric / immunoturbidimetric | SLEDAI-2K | No significant correlation between CRP and SLEDAI-2K in n=57 SLE; rs1205 minor allele beta=-0.27 (p=0.030-0.041) | 57 | cross-sectional | [enocsson-2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC7876312/) |
| urinary AGP [alpha-1-acid glycoprotein, ORM1] | urine | ELISA | LN-active-vs-inactive | AUC 0.920 (UK cohort); 0.991 (US cohort); 0.949 combined - as panel member with ceruloplasmin/LPGDS/transferrin | 91 | cross-sectional | [smith-2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5203828/) |
| urinary ceruloplasmin [CP] | urine | ELISA | LN-active-vs-inactive | AUC 0.92/0.991/0.949 as panel member (AGP+CP+LPGDS+TF) | 91 | cross-sectional | [smith-2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5203828/) |

### CBC-derived ratios

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| NLR [neutrophil-to-lymphocyte ratio] (unv.) | whole-blood | automated CBC differential | SLEDAI | AUC 0.747; sens 71.9%, spec 75% (Zhang 2024 ref [76]) | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |
| PLR [platelet-to-lymphocyte ratio] (unv.) | whole-blood | automated CBC differential | SLEDAI | SMD 0.604 (95% CI 0.299-0.909) - Zhang 2024 ref [66] | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |
| SII [systemic immune-inflammation index, platelet x neutrophil / lymphocyte] | whole-blood | automated CBC differential | SLEDAI | AUC 0.930 at cutoff 681.3 (sens 77%, spec 76%); SLEDAI vs SII Pearson r=0.698, p=0.01 | 137 | case-control | [akdogan-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11095327/) |

### Other

| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |
|---|---|---|---|---|---:|---|---|
| CD56bright NK ratio [CD56brightCD16- NK / total NK] (unv.) | whole-blood | flow cytometry | SLEDAI | AUC 0.722-0.773 (severity / LN stratification) - Zhang 2024 ref [69] | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |
| HMGB1 [high-mobility group box 1] (unv.) | serum | ELISA | SLEDAI-2K | AUC 0.843 (95% CI 0.783-0.903); r=0.653 with SLEDAI-2K - Zhang 2024 ref [79] | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |
| IGBP1 [immunoglobulin-binding protein 1] (unv.) | serum | ELISA | LN-active-vs-inactive | Sens 93.8%, spec 96.9% at 547.45 ng/mL for active LN (Zhang 2024 ref [68]) | — | scoping-review | [zhang-2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/) |
| urinary LPGDS [lipocalin-like prostaglandin D synthase, PTGDS] | urine | ELISA | LN-active-vs-inactive | AUC 0.92/0.991/0.949 as panel member (AGP+CP+LPGDS+TF) | 91 | cross-sectional | [smith-2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5203828/) |
| urinary transferrin [TF] | urine | ELISA | LN-active-vs-inactive | AUC 0.92/0.991/0.949 as panel member (AGP+CP+LPGDS+TF) | 91 | cross-sectional | [smith-2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5203828/) |

## How this corpus was built

Rows were assembled in two passes. First pass: every (marker, comparator) explicitly named in LANDSCAPE.md §1b/§3a/§3b was extracted from its primary source by WebFetch and the verbatim effect-size figure recorded — 29 rows. Second pass: snowballed from the Zhang 2024 scoping review (LANDSCAPE §1a) to fill out the panel-coverage criteria; these 20 rows quote Zhang's text verbatim and are marked `unverified=True` because the upstream primary papers were not re-extracted in Phase 1. The schema (`src/corpus_schema.py`) uses pydantic to validate every row against controlled vocabularies for class, sample type, effect metric, and comparator.

Five LANDSCAPE-vs-primary discrepancies were surfaced and corrected during Phase 1 (Liu→Akdogan, Brunner-2016→Brunner-2012+Smith-2016, vanDenHoogen-2020→2018, Munroe FRI score range −30..+30→−6.4..+9.0, Steiman-2010-SACQ→Miyawaki-2018). Full details in `corpus/CORPUS_NOTES.md`.

## Inputs Phase 2 should consume

- `corpus/markers.jsonl` — canonical machine-readable corpus.
- `corpus/markers.csv` — flat tabular form for spreadsheet review.
- `corpus/CORPUS_NOTES.md` — discrepancy log, spot-check trail, known gaps, and the 20-row UNVERIFIED list.
- This deliverable (`deliverables/01-marker-corpus.md`) — human-facing presentation regenerable from the JSONL.
