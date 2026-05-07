# Scoring rationale — Phase 2 prioritization

## Use case the score is calibrated for

The score targets the project's stated use case in `README.md` §goal:
**at-home, repeat, longitudinal disease-activity monitoring** for SLE.
It is *not* calibrated for one-shot diagnosis (where AVISE Lupus
already exists), nor for hospital-grade flare risk-stratification
(where the Progentec FRI exists with venous draws). This calibration
choice flows through every criterion below — the most consequential
effect is that **serum/plasma analytes are systematically penalised
on sample-accessibility**, even when their effect-size literature is
strong, because a venous draw at home is the friction point the
project is trying to design around.

If the use case were re-framed (e.g. "predict 12-week flare from a
single phlebotomy visit"), the weights would change — the BLyS-like
B-cell-axis markers would rank far higher.

## Criteria and weights

| Criterion | Weight | What it measures |
|---|---:|---|
| `effect_size` | 0.30 | Strength of the marker–activity association (Spearman r, AUC, sens-spec, OR…) reported in the corpus row, normalised to [0,1]. Panel-component rows down-weighted by 0.6× so individual analytes don't inherit panel-level AUCs as if they were single-marker performance. Unverified rows down-weighted by 0.7×. |
| `replication` | 0.10 | Number of distinct primary citations for the marker in the corpus. 1 → 0.30, 2 → 0.60, 3 → 0.85, ≥4 → 1.00. Low weight because Phase 1 is biased toward meta-analyses, which already pool replication. |
| `sample_accessibility` | 0.20 | Best home-deployable sample type seen for the marker. urine = sweat = 1.00, saliva = interstitial = 0.85, whole-blood (finger-prick CBC viable) = 0.50, plasma/serum (venous) = 0.40, PBMC (cell isolation needed) = 0.15. |
| `lod_fit` | 0.15 | Curated estimate of whether a home-format assay can hit the analyte's required limit-of-detection given the analyte's circulating concentration. CBC ratios at 1.0; urinary markers 0.7–0.95; serum cytokines 0.30–0.45; flow-only markers 0.20. |
| `orthogonality` | 0.15 | Information added beyond the standard-of-care complement+anti-dsDNA panel. The SOC components themselves score ~0.05; IFN-pathway markers score 1.00; LN-specific urinary markers 0.85–0.90. |
| `actionability` | 0.10 | Therapeutic linkage — does monitoring this marker change a treatment decision? BAFF→belimumab (1.00), IFN-pathway→anifrolumab (0.85–0.95), complement→treat-to-target (0.70), CBC ratios with no specific therapy (0.30). |

The weights total 1.0. The two highest weights — `effect_size` (0.30)
and `sample_accessibility` (0.20) — encode the project's two pivotal
constraints: the marker has to actually track activity, *and* the
device has to be home-format. Without both, no panel proposal in
Phase 5 can clear the §3c LoD envelope.

LANDSCAPE-anchored justifications for the relative weights:

- **`effect_size` 0.30 (highest).** LANDSCAPE §3a anchors target
  effect sizes (CXCL10 r ≈ 0.29, anti-C1q AUC 0.84, FRI AUC 0.755);
  the entire question of which marker is *informative* lives here.
- **`sample_accessibility` 0.20.** README §goal *defines* the project
  as home-monitoring. The ALCAM precedent (Stanley 2022) and the
  Caltech sweat patch (Tu 2023) are LANDSCAPE-cited exactly because
  they sidestep venous draws.
- **`lod_fit` 0.15.** LANDSCAPE §3c gives explicit LoD envelopes
  per analyte — this criterion binds Phase 2 to those envelopes
  before Phase 5 has to.
- **`orthogonality` 0.15.** The SACQ literature (LANDSCAPE §3a) and
  Petri 2013 already establish what C3+anti-dsDNA can do; a new
  panel only justifies its existence by adding signal.
- **`actionability` 0.10.** LANDSCAPE §1c (Vital 2022 anifrolumab
  IFNGS) and §2a (BLISS belimumab) provide the therapy linkages;
  weight kept modest because actionability is a downstream clinical-
  pull argument, not direct evidence of the marker's signal.
- **`replication` 0.10 (lowest).** Most corpus rows already come
  from meta-analyses (Lee 2019, Yin 2012) which internally
  aggregate cohorts. Re-counting cohorts at this stage would
  double-count. Kept non-zero so that single-cohort-only entries
  (Akdogan 2024 SII, Munroe 2023 FRI) don't read as identical to
  meta-analytic ones.

## Top-10 walkthrough

Score: total = Σ weight × score, all components ∈ [0, 1].

### 1. ALCAM — 0.846

ALCAM wins on every criterion that matters for this use case:
**effect_size 0.86** (AUC 0.93 active-LN-vs-healthy is among the
strongest single-marker numbers in the corpus, only matched by
unverified outlier figures); **sample_accessibility 1.00** (urine);
**lod_fit 0.95** (the Stanley 2022 device shows a home-format LFA
with 20 µL urine, 35 min, smartphone read — the LoD envelope is
demonstrably met, not assumed); **orthogonality 0.90** (LN-specific,
adds substantially over systemic SOC); **actionability 0.80**
(belimumab and voclosporin LN labels). Replication is the one weak
spot (0.30, only Stanley 2022 verified at the device-level), but at
30% weight the criterion is too small to dislodge ALCAM. ALCAM is
the deliverable's top pick essentially for the reason the corpus
exists: it's the only marker that's been demonstrated end-to-end as
a home device on real patients.

### 2. uKIM-1 — 0.745

Tubular-injury marker, strong urinary LN signal, and importantly
distinct mechanism from ALCAM (cell adhesion vs proximal-tubule
injury). Score breakdown: effect 0.70 (Zhang 2024 reports sensitivity
data, treated as conservative AUC 0.85 → strength 0.70), accessibility
1.00, lod_fit 0.75, orthogonality 0.85, actionability 0.65.
Unverified penalty already applied. Sits comfortably above the rest
because uKIM-1 is the second-most-mechanism-orthogonal urine marker
to ALCAM. **Caveat:** the underlying number is from Zhang 2024 ref
[71] not re-extracted in Phase 1; if Phase 3 in-silico fails to
support a tubular-injury signature, uKIM-1 drops.

### 3-5. Smith 2016 urinary panel — urinary transferrin (0.684), AGP (0.676), ceruloplasmin (0.676)

These three are tied except for actionability. They share Smith
2016's panel-level AUC 0.949 (combined) — already down-weighted by
0.6× to 0.504 in this scoring (panel-component flag), reflecting
that no individual marker has a published single-marker AUC that
strong. They cluster because the Smith 2016 paper does not break
out per-marker performance. **A reader should treat these three as
one candidate panel — the AGP+ceruloplasmin+transferrin triad —
not three independent picks.** This is flagged in the rationale
because the ranking at face value double-or-triple-counts the
underlying evidence.

### 6. SII — 0.673

The single CBC-derived ratio in the top-10 and the only home-
deployable analyte that uses standard hematology. Score breakdown:
effect 0.86 (Akdogan 2024 AUC 0.930, but flagged single-cohort
outlier — the wider literature reports 0.7–0.85), accessibility 0.50
(whole-blood; finger-prick CBC is feasible but not trivial),
lod_fit 1.00 (CBC is already a routine measurement),
orthogonality 0.70, actionability 0.30. SII's accessibility score
is the cap — if a finger-prick automated CBC platform proves
home-deployable (the criterion drives this decision), SII jumps to
top-3 territory. Worth bundling with another marker for orthogonal
mechanism (e.g. SII + uALCAM as a two-readout device).

### 7. urinary LPGDS — 0.664

Smith 2016 panel member, effect-size and accessibility identical to
positions 3–5; loses 0.02 on lod_fit (LPGDS has a less mature ELISA
landscape than transferrin/AGP/ceruloplasmin) and a further 0.05 on
actionability (no LPGDS-targeted therapy or LN-treat-to-target
linkage). Same caveat about treating Smith-2016 panel members as
one candidate.

### 8-9. uNGAL (0.668), uMCP-1 (0.660)

The two most-reported urinary markers in the LN literature; Zhang
2024 carries them with strong individual-cohort numbers (uNGAL AUC
0.996, uMCP-1 AUC 0.82–0.87). The corpus marks both `unverified`
because the underlying primary papers were not re-extracted in
Phase 1, so the unverified penalty knocks effect-size strength to
0.378 (uNGAL) and 0.350 (uMCP-1). They still rank top-10 because
all of accessibility, orthogonality, and actionability are high.
**Phase 3 priority:** re-extract these from Brunner 2012 (PMC3381849)
as the first task — if their primary numbers replicate, both jump
significantly.

### 10. uVCAM-1 — 0.647

Same family as ALCAM (adhesion molecule) but with weaker reported
effect-size. Treated as a panel-bundling candidate rather than a
standalone proposal — the ALCAM+VCAM-1+PF4 multi-marker urine
cassette is the obvious Phase 5 panel.

## Why anti-C1q (Yin 2012, AUC 0.84) ranks below ALCAM (Stanley 2022, AUC 0.93)

(Anti-C1q is rank 22; ALCAM is rank 1.)

The two markers' raw effect sizes are not as far apart as the
ranking suggests — strength 0.68 (anti-C1q) vs 0.86 (ALCAM). The
17-position gap is driven by three other criteria:

- **Sample type.** anti-C1q is serum (accessibility 0.40), ALCAM is
  urine (accessibility 1.00). At 20% weight that's a 0.12-point
  gap in the total score — already enough to swap several positions.
- **LoD fit / device precedent.** ALCAM has a published, validated,
  home-format device (Stanley 2022 LFA + smartphone, 20 µL, 35 min,
  AUC 0.93 in 60-patient cohort). anti-C1q has no such precedent —
  it lives in clinical-laboratory ELISA. lod_fit 0.95 vs 0.70.
- **Replication.** Yin 2012 is a 25-study meta-analysis (n = 2,502
  SLE / 1,317 LN) — strong replication. ALCAM has only Stanley 2022
  verified end-to-end at the device level. So **anti-C1q out-scores
  ALCAM on replication** (0.30 vs 0.30 here, but anti-C1q is at the
  upper end of single-source — if we counted the 25 pooled cohorts,
  it would win). Replication is only weighted 0.10, so this doesn't
  flip the ordering.

The rank gap should therefore not be read as "anti-C1q is unimportant"
— it's "anti-C1q is the right marker for a serum-based diagnostic
device, which is not the device this project is targeting." If
Phase 4's transduction catalog surfaces a credible micro-fluidic
serum POC at sub-mg/L LoD, anti-C1q's score should be rerun with a
*sample_accessibility* boost specific to that platform.

## Leave-one-criterion-out sensitivity sweep

Top-5 under each ablation, with weights renormalised over the
remaining five criteria:

| Dropped criterion | Top-5 in order | Δ from baseline |
|---|---|---:|
| _baseline_ | ALCAM, uKIM-1, urinary transferrin, urinary AGP, urinary ceruloplasmin | — |
| `effect_size` | ALCAM, uMCP-1, uNGAL, uVCAM-1, uKIM-1 | 3 of 5 changed |
| `replication` | ALCAM, uKIM-1, urinary transferrin, urinary AGP, urinary ceruloplasmin | 0 |
| `sample_accessibility` | ALCAM, SII, uKIM-1, Galectin-9, urinary transferrin | 3 of 5 changed |
| `lod_fit` | ALCAM, uKIM-1, urinary AGP, urinary ceruloplasmin, urinary transferrin | 0 (same set, reordered within positions 3–5) |
| `orthogonality` | ALCAM, uKIM-1, SII, urinary transferrin, urinary AGP | 1 of 5 changed |
| `actionability` | ALCAM, uKIM-1, SII, urinary transferrin, urinary AGP | 1 of 5 changed |

**Pass-rate against the success criterion (≤ 2 of top-5 change
under any ablation):** 4 of 6 LOO ablations clear the bar. The two
that fail (`effect_size` and `sample_accessibility`) are the two
heaviest-weighted criteria — they are *expected* to load-bear the
ranking, and the ablation correctly reveals that. Both ablations
preserve **ALCAM at #1** and **uKIM-1 inside top-5**, so the
*headline* picks are robust; the volatility is in positions 3–5.

The success-criterion alternative — "documenting which weights the
ordering hinges on" — is satisfied by this table:

- **The ALCAM-#1 conclusion does not depend on any single
  criterion.** ALCAM stays #1 across all ablations.
- **The uKIM-1 #2 conclusion depends mildly on effect_size.**
  Dropping effect_size moves uKIM-1 to #5; the other unverified
  urinary chemokines (uMCP-1, uNGAL, uVCAM-1) take 2-4.
- **Positions 3-5 are panel-correlated.** When effect_size or
  accessibility weights change, the Smith 2016 panel members rotate
  among themselves and against the unverified urinary chemokine
  cluster. This volatility is not a flaw of the ranking — it
  reflects that those markers genuinely have very similar evidence
  bases and the ordering should not be over-interpreted.
- **SII's appearance at #6 (and as high as #2 when accessibility is
  dropped) is the single non-urine signal.** It says: among
  blood-based markers, only the CBC-derived ratio survives the home-
  format constraint, and even that depends on a finger-prick CBC
  device.

## Caveats Phase 5 must honor

- The **top-5 has 4 urine markers** because the home-format use case
  forces it. If Phase 5 picks 5 device-plus-panel proposals all
  built on urine, that is *not* a defect of the ranking — it is the
  ranking telling you the home-format constraint is binding.
- **Smith 2016 panel members (positions 3-5 plus 7) are correlated.**
  Phase 5 should treat them as a single panel proposal
  (AGP+ceruloplasmin+LPGDS+transferrin), not four separate
  proposals.
- **Unverified rows penalty.** uKIM-1, uNGAL, uMCP-1, uVCAM-1, uPF4,
  HMGB1, IGBP1, IFN-pathway-mRNA markers all carry a 0.7× scaling
  on effect-size. Phase 3 in-silico validation should re-test the
  IFN-pathway mRNA markers (CXCL10, MX1/MX2, IFI27, IFI44) and
  the BAFF/MCP-1 transcripts; primary-source re-extraction should
  hit Brunner 2012 for uNGAL/uMCP-1/uKIM-1/uVCAM-1.
- **Anti-dsDNA at rank 40 is *not* a recommendation against measuring
  it.** anti-dsDNA + C3/C4 is the standard-of-care input every
  proposal will be evaluated against; the orthogonality criterion
  (~0.05) explicitly down-weights SOC because the project is
  designing a *complement* to standard care, not a replacement.

## Outputs Phase 3 / Phase 5 should consume

- `corpus/ranked_markers.csv` — full 46-marker ranked CSV with
  per-criterion sub-scores.
- `corpus/loo_sweep.json` — top-5 under each LOO ablation
  (auto-generated; do not hand-edit).
- This file (`notes/scoring_rationale.md`) — rationale and pivot
  notes.

## Pre-Phase-4 update (Brunner 2012 + Soliman 2022 + Yu 2020 re-extraction, 2026-05-07)

Five urinary LN markers (uMCP-1, uVCAM-1, uPF4, uKIM-1, uNGAL) had
their effect-size figures re-extracted from primary cohort sources
rather than the Zhang 2024 scoping review. ALCAM gained a second
primary cohort (Soliman 2022). This is documented in
`corpus/CORPUS_NOTES.md` § "Pre-Phase-4 corpus update".

The ranking changed materially:

| Rank | Marker | Old rank | Old total | New total |
|---:|---|---:|---:|---:|
| 1 | ALCAM | 1 | 0.846 | 0.876 |
| 2 | uVCAM-1 | 10 | 0.647 | 0.770 |
| 3 | uMCP-1 | 9 | 0.660 | 0.747 |
| 4 | uNGAL | 7 | 0.668 | 0.723 |
| 5 | uPF4 | 11 | 0.630 | 0.693 |
| 6 | uKIM-1 | 2 | 0.745 | 0.691 |

uKIM-1 fell from #2 to #6 because Yu 2020's primary AUC 0.76 is
lower than the AUC ~0.85 the Zhang-secondary figure implied. The
five other urinary markers gained ranking by either gaining
verified-row status (effect-size strength × 1/0.7 boost) or
gaining replication count (ALCAM).

**LOO robustness improved.** The pre-update ranking failed the "≤ 2
of top-5 change" criterion under two ablations (effect_size,
sample_accessibility). The post-update ranking passes it under all
six ablations:

| Dropped | New top-5 | Δ |
|---|---|---:|
| _baseline_ | ALCAM, uVCAM-1, uMCP-1, uNGAL, uPF4 | — |
| `effect_size` | ALCAM, uMCP-1, uNGAL, uVCAM-1, uKIM-1 | 1 of 5 changed |
| `replication` | ALCAM, uVCAM-1, uMCP-1, uNGAL, uPF4 | 0 |
| `sample_accessibility` | ALCAM, SII, uVCAM-1, uMCP-1, uNGAL | 1 of 5 changed |
| `lod_fit` | ALCAM, uVCAM-1, uMCP-1, uNGAL, uPF4 | 0 |
| `orthogonality` | ALCAM, uVCAM-1, uMCP-1, uNGAL, SII | 1 of 5 changed |
| `actionability` | ALCAM, uVCAM-1, uMCP-1, uNGAL, SII | 1 of 5 changed |

**Phase 5 implication: the top-5 is now five urinary LN markers
(ALCAM + uVCAM-1 + uMCP-1 + uNGAL + uPF4) plus uKIM-1 right behind.**
Phase 5's natural lead candidate is a multiplex urine cassette
combining ALCAM with two or three of (uVCAM-1, uMCP-1, uPF4, uKIM-1)
— the panel that Soliman 2022 specifically frames as "surpassing
conventional metrics" for cSLE LN activity. uNGAL belongs in a
chronicity panel rather than an activity panel — flagged for Phase
5 to honor.

## Phase 3 revisions (in-silico audit, 2026-05-06)

Re-derivation of effect sizes for the mRNA-mappable subset of the
ranked corpus on three GEO PBMC / whole-blood series (GSE39088 n=142,
GSE49454 n=177, GSE65391 n=996; total 1,159 SLE / 156 healthy across
two platforms) — see `notes/insilico_validation.md` for the per-
marker walkthrough and `corpus/insilico_results.csv` for the raw
84-row table.

**Aggregate result: 81 / 84 series-level evaluations (96.4%) are
concordant or null vs the literature direction.** The Phase 2 ranking
survives the in-silico pressure test on aggregate. Three localised
revisions, none of which touch the top-10:

- **APRIL (rank 21) — direction-context annotation, no rank
  change.** The in-silico SLE-vs-healthy test returned positive
  log2FC in 2 of 3 series (corpus row direction = `inverse`,
  flagged opposite-sign by the script). The corpus row's `inverse`
  direction is correct *for within-SLE disease activity* (Stohl
  2004), but APRIL is in fact elevated in SLE *vs healthy*. The two
  questions are different. Phase 5 should treat APRIL as a
  within-SLE longitudinal flare-down-correlate, not a SLE-vs-healthy
  diagnostic.
- **HMGB1 (rank 23) — down-weight; no rank change.** HMGB1 mRNA does
  not separate SLE from healthy in any of the three GEO series
  (|log2FC| < 0.1 in all three; one weakly opposite). The Zhang
  2024 ref [79] AUC 0.843 was from a *neuropsychiatric SLE* cohort
  using *serum protein*. Phase 5 should treat HMGB1 as an NPSLE-
  specific serum-protein candidate, not a general SLE marker. Already
  ranked outside top-10.
- **Cytokines that don't show in mRNA — IL-6, IFN-γ, IL-17A, TNF-α,
  OPN, MIG/CXCL9 — Phase 5 device-design constraint added.** All
  six returned null across all three series. The corpus rows stay;
  the in-silico finding adds a constraint Phase 5 must honor: any
  device for these analytes must measure them as **protein, not
  mRNA**. RT-qPCR-on-paper proposals for the FRI-style panel are
  ruled out for these six analytes.

**The largest positive finding from Phase 3 — IFN signature is the
strongest replicating biology in the corpus.** Eleven IFN-inducible
genes plus EPSTI1 and Siglec-1 return unanimous-or-near-unanimous
concordant signal across the three series, with effect sizes
> 2 log2. **Phase 5 implication: re-prioritise Galectin-9 (serum
protein, IFN-α surrogate, currently rank 14) as a Plan B candidate
if the urinary panel does not clear the §3c LoD envelope.** Galectin-
9 lost its Phase 2 ranking position to sample-accessibility weight,
not to weak biology — the biology is now the most-replicated in the
corpus.
