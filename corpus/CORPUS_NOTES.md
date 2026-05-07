---
id: 2026-05-06-lupus-markers
title: CORPUS_NOTES — Phase 1 marker corpus shape, gaps, and discrepancies
created: 2026-05-06
---

# Phase 1 corpus notes

The corpus lives at `corpus/markers.jsonl` (canonical machine-readable)
and `corpus/markers.csv` (flat, for human review and Phase 2 ranking).
Schema: `src/corpus_schema.py`. Build script: `src/build_corpus.py`.

## Shape

- **49 rows / 46 distinct markers** (target was ≥30).
- **By class** — autoantibody 6, chemokine 6, cytokine 7, complement 3,
  ifn-pathway 4, b-cell-axis 2, cbc-derived 3, acute-phase 3,
  adhesion-molecule 3, soluble-receptor 5, tubular-injury 2, other 5.
- **By sample type** — serum 19, urine 13, plasma 10, whole-blood 6,
  pbmc 1.
- **Unverified rows** — 20 / 49 (all snowball additions sourced from
  Zhang 2024 scoping review without re-extraction from the upstream
  primary paper). 29 rows are primary-source-verified in this Phase 1
  pass.

All marker classes named in the Phase 1 success criterion are present:
complement (C3, C4, anti-C1q), autoantibodies (anti-dsDNA, anti-Sm,
anti-Ro, anti-C1q, anti-GAPDH), interferon-pathway surrogates
(CXCL10/IP-10, Galectin-9, Siglec-1, MX2, EPSTI1), B-cell axis
(BLyS/BAFF, APRIL), CBC-derived ratios (NLR, PLR, SII), CRP, the
Munroe FRI-11 cytokine panel members (OPN, TNFRI, TNFRII, MCP-1,
IFN-γ, MIG/CXCL9, IL-6, IL-10, IL-17A, BLyS, CRP), and urinary panel
members (uMCP-1, uNGAL, uVCAM-1, uALCAM, uKIM-1, uPF4, usCD163,
plus the AGP/ceruloplasmin/LPGDS/transferrin set from Smith 2016).

## Verification trail

Of the 29 primary-source-verified rows, every effect_value was
WebFetched from the cited URL during this Phase 1 pass and the figure
quoted verbatim into the row. The verification covers:

- Lee 2019 (CXCL10 serum + urine)
- Yin 2012 (anti-C1q × 2 comparators)
- Petri 2013 (BLyS, anti-dsDNA, low C3 in BLISS placebo)
- Stohl 2004 (APRIL inverse correlation)
- Stanley 2022 (urine ALCAM × 2 comparators)
- von Stuckrad 2020 (Siglec-1)
- Enocsson 2021 (CRP non-correlation in SLE)
- Akdogan 2024 (SII; see Discrepancy 1 — this is NOT the Liu 2024
  attribution carried in LANDSCAPE)
- Smith 2016 (urinary AGP / ceruloplasmin / LPGDS / transferrin panel
  × 4 rows; see Discrepancy 2 — this is NOT the Brunner 2016
  MCP-1/NGAL/VCAM-1/ALCAM/KIM-1 attribution in LANDSCAPE)
- Matsuoka 2020 (Galectin-9; see Discrepancy 3 — this is not
  van den Hoogen 2020 as LANDSCAPE attributes)
- Munroe 2023 (FRI-11 + 9 panel-component rows; see Discrepancy 4 on
  the −30/+30 vs −6.4/+9.0 score-range mismatch)
- Steiman 2010 (SACQ; see Discrepancy 5 — abstract directly
  contradicts LANDSCAPE attribution)

## Spot-check (Phase 1 success-criterion: 10% reproduces from URL)

Five rows were re-fetched from the cited URL after the corpus was
built; all reproduced verbatim:

1. uNGAL (Zhang 2024 ref [71]): "When uNGAL level is above 59, the
   specificity and sensitivity of diagnosis of active nephritis are
   100%, 95%, AUC = 0.996" — matches `effect_value`.
2. HMGB1 (Zhang 2024 ref [79]): "r = 0.6527, p = .000, AUC (95%CI):
   0.843 (0.783–0.903)" — matches.
3. SII (Akdogan 2024): "cut-off value was determined as 681,3
   presenting 77% sensitivity and 76% specificity (p<0.000 and
   AUC=0.930)" — matches.
4. CXCL10 serum (Lee 2019): pooled r=0.29 (0.22–0.35) from 7 studies,
   802 patients — matches.
5. ALCAM urine (Stanley 2022): AUC 0.93 (active LN vs healthy), AUC
   0.86 (vs SLE without active LN) — matches.

Reproduction rate: 5/5 sampled (≈10% of 49 rows).

## DISCREPANCIES vs LANDSCAPE.md (5 found)

These are author/citation/figure mismatches between LANDSCAPE.md and
the actual content at the cited URLs. The corpus rows reflect what
the *primary URL actually says*. LANDSCAPE.md should be amended in a
follow-up edit; these are flagged here, not silently corrected
upstream.

### Discrepancy 1 — Liu 2024 SII attribution

LANDSCAPE §1b/§3a attributes PMC11095327 to "Liu et al., 2024,
*Frontiers in Immunology*" with NLR/SII AUC 0.96/0.963 vs
SELENA-SLEDAI severe flare. The actual paper at that PMC ID is:
**Akdogan & Melikoglu, 2024, *Northern Clinics of Istanbul*,
"A potential biomarker of disease activity in systemic lupus
erythematosus, systemic immune-inflammation index"**, with a single
SII AUC of **0.930** (cutoff 681.3, 77% sens / 76% spec) on 68 SLE +
69 controls. There is no NLR-specific AUC in this paper.

The 0.96 figures may come from a different Liu-authored 2024 paper
(not located in this Phase 1 audit pass). Until that source surfaces,
the corpus carries Akdogan 2024 with verified AUC=0.930. The
LANDSCAPE §3a quoted SII AUC ≈ 0.708 from Zhang 2024 ref [76] is the
closer-to-consensus value for routine SII performance.

### Discrepancy 2 — Brunner 2016 urinary panel attribution

LANDSCAPE §1b/§2a describes PMC5203828 as Brunner 2016 with panel
members MCP-1, NGAL, VCAM-1, ALCAM, KIM-1. The actual paper at that
URL is:
**Smith et al., 2016, *Pediatric Nephrology*, "International
validation of a urinary biomarker panel for identification of active
lupus nephritis in children"**, reporting AGP, ceruloplasmin, LPGDS,
and transferrin (NOT MCP-1/NGAL/VCAM-1/ALCAM/KIM-1) as the optimal
combined panel (AUC 0.920 UK / 0.991 US / 0.949 combined; n=91).

Brunner is the senior author. The MCP-1/NGAL/VCAM-1/ALCAM/KIM-1 panel
LANDSCAPE describes is associated with a *different* Brunner paper
(likely Brunner et al. 2012, *Arthritis Rheum*) which was not
re-located in this audit. Corpus rows for uMCP-1, uNGAL, uVCAM-1,
uKIM-1 therefore cite Zhang 2024 (which carries them) rather than the
mis-attributed Brunner 2016 PMC ID, until the correct primary source
is recovered.

### Discrepancy 3 — Galectin-9 / van den Hoogen 2020 attribution

LANDSCAPE §1b cites PMC6984724 as van den Hoogen 2020 PLOS ONE on
Galectin-9. The actual paper at that URL is **Matsuoka et al., 2020,
*PLOS ONE***, reporting serum Gal-9 r=0.47 with SLEDAI-2K in n=58
recent-onset SLE + 31 healthy. ROC analysis was removed during peer
review per editorial history. Direction (positive correlation with
disease activity) and approximate magnitude are consistent with what
LANDSCAPE summarised, but the attribution is wrong.

### Discrepancy 4 — Munroe 2023 FRI score range

LANDSCAPE §2b and ROADMAP §Phase-5 quote the aiSLE FRI score range
as **−30 to +30**. The actual published range in Munroe 2023
(PMC10106527) is **−6.4 to +9.0** (with sens 97% at −6.4 and spec
98% at +9.0 cutoffs). The OR ≈ 5.2 figure LANDSCAPE quotes is
**OR ≈ 5.0** in the paper. AUC of the model is **0.755** (95% CI
0.660–0.849). All four corpus FRI-related rows use the actual
published numbers.

### Discrepancy 5 — Steiman 2010 / SACQ specificity

LANDSCAPE §3a attributes "combined progressive C3↓ + anti-dsDNA↑ →
specificity ≈ 97.8%" to "Steiman et al., 2010, *J Rheumatol*
37(9):1822–7" (PMID 20595281). The Steiman 2010 abstract explicitly
states the OPPOSITE: **"Fluctuations in anti-dsDNA or complement
levels did not predict flare"** in SACQ-SLE patients (56 of 924
cohort, median 158-week SACQ duration).

The 97.8% specificity figure must come from one of the *other* papers
synthesised in the Weinstein 2023 review of complement biomarkers
(PMC9953581) — possibly the original Walz LeBlanc / Gladman / Urowitz
SACQ work from the 1990s, not Steiman 2010. The corpus carries the
Steiman 2010 negative-result row verbatim and flags this as the most
load-bearing LANDSCAPE-vs-primary mismatch found in Phase 1.

## Known gaps

These are markers or evidence types named in the Phase 1 success
criteria or the LANDSCAPE that *should* eventually appear but do not
yet have a primary-source-verified row:

- **Rose 2021 IFN signature longitudinal effect** — fetch failed
  (HTTP 303 redirect). Need an alternate URL or PubMed mirror.
- **Soliman & Mohan 2017 quantitative urinary numbers** — only the
  abstract is visible at PubMed; full-text behind Elsevier paywall.
  uMCP-1, uNGAL, uVCAM-1, uKIM-1 rows therefore cite Zhang 2024 (which
  in turn cites primary cohort studies) rather than Soliman 2017
  directly. A Soliman full-text retrieval would let us re-anchor these
  rows on primary sources.
- **Rodero 2020 IFN protein signature r ≈ 0.45** — flagged
  `[UNVERIFIED]` in LANDSCAPE §3a; not added to the corpus in this
  pass because Phase 1 only adds rows whose figures we can confirm or
  explicitly mark unverified-from-Zhang. A focused Rodero re-extract
  is the right next step before Phase 2 weights bind to IFN-pathway.
- **Wallace 2019 Exagen RCT figures** — sens/spec at the alternate
  cutpoint mentioned in LANDSCAPE; primary text not pulled this pass.
- **Brunner et al. (the *other* paper, MCP-1/NGAL/VCAM-1/ALCAM/KIM-1)**
  — the actual primary citation for the urinary 5-marker panel that
  LANDSCAPE attributes to Brunner 2016 needs to be rediscovered;
  Brunner 2012 *Arthritis Rheum* is the most likely candidate.
- **Specific per-protein effect sizes in the Munroe FRI-11 panel** —
  the 11 panel-component rows currently carry only the panel-level
  AUC 0.755. Phase 2 will need per-protein betas / odds ratios from
  the Munroe supplement to weight components individually.
- **No row yet for serum complement *split products* (sC5b-9, C3a,
  Bb)** — Weinstein 2023 covers these and they are device-relevant
  alternatives to total C3/C4. Stretch addition before Phase 2.
- **No row for cell-bound complement activation products (CB-CAPs:
  EC4d, BC4d)** — these are the Exagen AVISE Lupus core; relevant for
  Phase 2 ranking and Phase 5 device matching.

## UNVERIFIED rows carried over

The 20 unverified rows are all sourced from Zhang 2024 (PMC11450456),
a scoping review. Their figures match Zhang's text verbatim
(spot-checked) but the underlying primary studies have NOT been
re-extracted in this pass. **Phase 2 must not bind weights to any of
these rows without a primary-source re-extraction.** The list:

1. uMCP-1
2. uNGAL (despite a confirmed AUC 0.996 in Zhang text — likely a
   single-cohort outlier; meta-analytic SROC-AUC across the wider
   literature is 0.92.)
3. uKIM-1
4. uVCAM-1
5. uPF4
6. usCD163
7. NLR (Zhang AUC 0.747 — closer to consensus than the LANDSCAPE
   0.96/0.963 outlier)
8. PLR (SMD 0.604)
9. HMGB1 (NPSLE-cohort AUC 0.843)
10. MX2 (qualitative)
11. EPSTI1 (qualitative)
12. CD56bright NK ratio (AUC 0.722–0.773)
13. IGBP1 (sens 93.8 / spec 96.9 at single cutoff — overfit risk)
14. sCD137 (qualitative)
15. sPD-1 (qualitative inverse)
16. anti-GAPDH (qualitative)
17. TNF-alpha (cutaneous AUC 0.716)
18. anti-Sm (diagnostic, not activity-tracking)
19. anti-Ro/SSA (diagnostic context)
20. C4 (no primary cohort number anchored yet; Petri 2013 reports low
    *C3* — not C4 — as the multivariate flare predictor)

## Pre-Phase-4 corpus update (added 2026-05-07)

Pre-Phase-4 priority 1 from ROADMAP.md: re-extracted the Brunner 2012
primary numbers for the urinary LN markers that were Zhang-2024-secondary
in the original Phase 1 corpus. Five corpus rows updated; the corpus
gained one row for ALCAM cross-cohort replication.

| Marker | Was | Now (primary) | Source |
|---|---|---|---|
| uMCP-1 | Zhang 2024 secondary, AUC 0.75–0.81 (unv.) | **AUC 0.82** single-marker (BAI ≥ 7), n=76 | Brunner 2012 (PMC3381849) |
| uVCAM-1 | Zhang 2024 secondary, AUC 0.75–0.81 (unv.) | **AUC 0.88** active-renal vs active-non-renal SLE; AUC 0.81 active vs inactive, n=109 | Soliman 2022 (PMC9204340) |
| uPF4 | Zhang 2024 secondary, AUC 0.75–0.81 (unv.) | **AUC 0.78** active-renal vs active-non-renal SLE, n=109 | Soliman 2022 |
| uKIM-1 | Zhang 2024 secondary, AUC unspecified (unv.) | **AUC 0.76 (95% CI 0.66–0.86)** active vs inactive LN, n=154 | Yu 2020 (PLOS One, Chinese cohort) |
| uNGAL | Zhang 2024 secondary, AUC 0.996 outlier (unv.) | **AUC 0.78 (95% CI 0.65–0.92)** for treatment-response prediction; **NULL for activity** in Brunner 2012's full n=76 biopsy cohort | Yu 2020; Brunner 2012 negative-result |
| ALCAM | Stanley 2022 only (1 cohort) | **+1 replication cohort**: Soliman 2022, AUC 0.83 active-renal vs active-non-renal | Soliman 2022 |

**Net effect on Phase 2 ranking:** four of the top-10 jumped, ALCAM
strengthened, ranking robustness improved sharply. New top-10:

1. ALCAM (0.876, was 0.846) — jumped because replication score went
   from 0.30 to 0.60 with the Soliman 2022 cross-cohort row.
2. uVCAM-1 (0.770, was rank 10 at 0.647)
3. uMCP-1 (0.747, was rank 9)
4. uNGAL (0.723, was rank 7) — verified now, but with a *weaker*
   single-marker activity signal than the Zhang figure suggested
   (0.78 vs 0.996). Held position via accessibility + orthogonality.
5. uPF4 (0.693, was rank 11)
6. uKIM-1 (0.691, was rank 2 — dropped because the verified primary
   AUC 0.76 is lower than the 0.85 the Zhang figure implied)
7-9. Smith 2016 panel members (unchanged at ~0.68)
10. SII (unchanged at 0.673)

**LOO sweep is now substantially more stable.** Pre-update, two of the
six LOO ablations (effect_size, sample_accessibility) flipped 3-4 of
top-5; now all six ablations preserve ≥4 of top-5. The Phase 2 success
criterion "≤ 2 of the top-5 change under each ablation" is met for
every ablation, no longer requiring the rationale-fallback.

**uNGAL now sits with a Phase 5 caveat.** Brunner 2012 explicitly
reports uNGAL was *not* differentially associated with LN activity in
the full biopsy cohort (n=76). Its only single-marker primary anchor
is treatment-response prediction (Yu 2020 AUC 0.78), and its main role
is as a chronicity-panel component (NGAL+GFR+MCP-1 AUC 0.83 in
Brunner 2012). Phase 5 should treat uNGAL as a panel-component, not
a standalone activity proposal. Documented in
`notes/scoring_rationale.md` Phase 3 revisions.

## Phase 3 in-silico audit notes (added 2026-05-06)

The Phase 3 in-silico re-derivation against three GEO series
(GSE39088 / GSE49454 / GSE65391; total 1,159 SLE + 156 healthy) is
documented in `notes/insilico_validation.md` with raw per-(series ×
marker) results in `corpus/insilico_results.csv`. Three corpus-level
take-aways for downstream phases:

1. **APRIL row (`stohl-2004`):** `direction=inverse` in the row is
   correct for within-SLE-activity; the in-silico SLE-vs-healthy test
   shows APRIL is elevated vs healthy. These are different questions
   — the corpus row stays as-is, but Phase 5 should not test APRIL
   as a diagnostic SLE-vs-healthy marker.
2. **HMGB1 row (`zhang-2024`):** AUC 0.843 is NPSLE-specific serum
   protein, not generalisable PBMC mRNA. Treat HMGB1 as an NPSLE-
   only Phase 5 candidate.
3. **Six secretion-driven cytokines** (IL-6, IFN-γ, IL-17A, TNF-α,
   OPN, MIG/CXCL9) returned null on PBMC mRNA in all three series.
   Their corpus rows stay (sample type is serum/plasma protein), but
   any Phase 5 device for them must capture protein, not mRNA.

The in-silico audit also supports re-prioritising **Galectin-9** for
serum-protein-based Phase 5 proposals: it ranked #14 in Phase 2 due
to sample-accessibility weight, but is the second-strongest IFN-
pathway replicator in the corpus.

## Inputs Phase 2 should consume

- `corpus/markers.jsonl` — canonical machine-readable corpus.
- The five DISCREPANCY blocks above — Phase 2 should treat the
  *primary-source* numbers (corpus rows), not the LANDSCAPE quotes,
  as authoritative when assigning weights.
- The UNVERIFIED list — each weighting criterion that depends on one
  of these markers must either fetch a primary source first or
  explicitly down-weight unverified rows.
- The 11 known gaps — none are blockers for Phase 2 starting, but
  the Rose 2021 / Rodero 2020 IFN-pathway gaps and the missing
  Brunner urinary-panel primary source are the most load-bearing.
