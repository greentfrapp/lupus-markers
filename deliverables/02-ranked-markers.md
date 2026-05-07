# Phase 2 deliverable — ranked SLE biomarker list

## What this document is

This is a ranked list of biomarkers — measurable substances in blood, urine, or other body fluids — that could form the basis of an at-home device for monitoring systemic lupus erythematosus (SLE, a chronic autoimmune disease). Phase 1 of the project assembled a corpus of 50 candidate markers from the published literature. This phase ranks them for the specific question: *which markers would actually work in a home device that a lupus patient uses repeatedly to track their own disease activity?*

The use-case framing matters. Many biomarkers track lupus activity well *in a hospital lab*. Far fewer survive the extra constraints that come with home use — non-venous sample (no phlebotomist), low-cost readout (no plate reader), and a signal that adds something beyond the standard-of-care tests a doctor already orders. The ranking encodes those constraints. If you re-frame the use case (e.g. "single phlebotomy visit at month-3 of belimumab therapy"), the ranking changes substantially.

## Where to read what

- **This file** — top-10 ranking, headline interpretation, robustness check.
- **[`02-supp-scoring-methodology.md`](./02-supp-scoring-methodology.md)** — full scoring metric: every weight, every lookup table, every penalty rule, regenerated from the live scorer.
- **`corpus/ranked_markers.csv`** — full 47-marker ranking with per-criterion sub-scores (this file shows only the top 10).
- **`notes/scoring_rationale.md`** — per-marker walkthrough, the explicit explanation of why marker X out-ranks marker Y, and the rationale for revisions made during the Phase 3 in-silico audit and the Brunner 2012 re-extraction.
- **`src/score_markers.py`** — the scorer itself, re-runnable end-to-end. The supplementary methodology document is regenerated from this file's contents.

## Top 10 markers

Each row shows the marker's rank, name, biomarker class, the best home-deployable sample type seen for that marker in the corpus, the total weighted score (a number in [0, 1]), and the six per-criterion sub-scores that combine to produce the total.

| Rank | Marker | Class | Sample (best) | Total | Effect | Repl | Access | LoD | Orth | Action |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | **ALCAM** | adhesion-molecule | urine | 0.875 | 0.86 | 0.60 | 1.00 | 0.95 | 0.90 | 0.80 |
| 2 | **uVCAM-1** | adhesion-molecule | urine | 0.770 | 0.76 | 0.30 | 1.00 | 0.80 | 0.85 | 0.65 |
| 3 | **uMCP-1** | chemokine | urine | 0.747 | 0.64 | 0.30 | 1.00 | 0.85 | 0.85 | 0.70 |
| 4 | **uNGAL** | tubular-injury | urine | 0.723 | 0.56 | 0.30 | 1.00 | 0.85 | 0.85 | 0.70 |
| 5 | **uPF4** | chemokine | urine | 0.693 | 0.56 | 0.30 | 1.00 | 0.75 | 0.85 | 0.55 |
| 6 | **uKIM-1** | tubular-injury | urine | 0.691 | 0.52 | 0.30 | 1.00 | 0.75 | 0.85 | 0.65 |
| 7 | **urinary transferrin** | other | urine | 0.684 | 0.50 | 0.30 | 1.00 | 0.85 | 0.80 | 0.55 |
| 8 | **urinary AGP** | acute-phase | urine | 0.676 | 0.50 | 0.30 | 1.00 | 0.80 | 0.80 | 0.55 |
| 9 | **urinary ceruloplasmin** | acute-phase | urine | 0.676 | 0.50 | 0.30 | 1.00 | 0.80 | 0.80 | 0.55 |
| 10 | **SII** | cbc-derived | whole-blood | 0.673 | 0.86 | 0.30 | 0.50 | 1.00 | 0.70 | 0.30 |

**Reading the columns** (each is a [0, 1] score; the supplement defines the exact mapping):

- **Effect** — strength of the published association between the marker and lupus disease activity. Larger Spearman correlation, larger area under the ROC curve (AUC), or larger odds ratio → higher score.
- **Repl** — how many independent published cohorts have reported the marker. Capped at 1.0 for ≥ 4 cohorts.
- **Access** — how easy it is to collect the sample at home. Urine and sweat = 1.0; finger-prick whole-blood = 0.5; venous serum / plasma = 0.4; isolated cells = 0.15.
- **LoD** — *limit of detection*. Whether a home-format assay can plausibly detect the marker at the relevant concentration (curated per-marker; some analytes are present at milligrams-per-litre and trivial to detect, others at picograms-per-millilitre and require lab equipment).
- **Orth** — *orthogonality* to the standard-of-care lupus panel (complement proteins C3 / C4, anti-double-stranded-DNA antibody). C3, C4, and anti-dsDNA themselves score near 0 (they *are* the standard); markers that capture different biology score higher.
- **Action** — *therapeutic actionability*: does monitoring this marker change a treatment decision? Higher when the marker maps to an approved drug (e.g. BLyS / BAFF → belimumab; the type-I interferon signature → anifrolumab).

**Weights:** Effect 0.30, Access 0.20, LoD 0.15, Orth 0.15, Action 0.10, Repl 0.10. Justifications anchored to the LANDSCAPE evidence document live in the supplement.

## Headline result

**ALCAM, measured in urine, is the unambiguous #1.** ALCAM (activated leukocyte cell adhesion molecule, CD166) shows up in urine when there is active inflammation in the kidney — a common and serious lupus complication called lupus nephritis. It wins the ranking because it is the only marker in the corpus that has been demonstrated end-to-end as a working home-format device on real patients. Stanley et al. (2022) built a smartphone-read lateral-flow assay (think pregnancy-test strip plus a phone-camera readout) that uses 20 microlitres of urine and gives a result in 35 minutes, with an AUC of 0.93 distinguishing active lupus nephritis from healthy controls and 0.86 distinguishing active lupus nephritis from lupus patients without active kidney disease.

**Positions 2–10 are mostly more urine markers, plus one blood-cell-count ratio.** Eight of the top ten are urinary markers; one is SII, the *systemic immune-inflammation index* — the ratio platelets × neutrophils / lymphocytes computed from a routine complete blood count. This concentration of urine markers in the top 10 is **not an artefact of how the score was tuned**. It is the home-format constraint binding on the ranking. Excellent serum biomarkers — CXCL10 (an interferon-induced chemokine), Galectin-9 (a serum surrogate for the type-I interferon signature), Siglec-1 — land at ranks 12, 14, and 20 because none of them have a published home-deployable assay format and all three require a venous blood draw.

**A note about Phase 5 panel design.** Four of the top-ten markers (positions 3, 4, 5 and 7 — urinary transferrin, α1-acid-glycoprotein, ceruloplasmin, and lipocalin-like prostaglandin-D synthase) all come from a single published panel — Smith et al. (2016), who reported a combined-panel AUC of 0.949 for active lupus nephritis but did not break out per-marker single-marker AUCs. The scorer applies a panel-component down-weight (0.6×) to keep these from inheriting the full panel-level AUC as if it were each marker's individual performance. Even so, Phase 5 should treat them as a single panel proposal, not four independent picks.

## How robust is this ranking? — leave-one-criterion-out check

**The question this answers:** if a reader disagrees with one of the six criteria, does the whole ranking fall apart? Or is the headline robust regardless of which criterion you discount?

**The procedure.** For each of the six criteria in turn, drop it from the score, re-distribute its weight evenly across the remaining five (so the weights still sum to 1.0), and re-run the ranking. That gives seven runs total — the baseline plus one ablation per criterion. If dropping a criterion barely changes the top-5, that criterion was not load-bearing. If dropping it flips most of the top-5, the ranking hinges on that criterion and a reader who disagrees with how that criterion is defined or weighted has a real argument.

**Limitation.** This procedure tests each criterion *one at a time*. It does not test pairs — dropping `sample_accessibility` and `lod_fit` *together* could still flip the ranking even when dropping either one alone does not. A pair-wise sweep would be the natural next step if higher-confidence robustness were needed.

Top-5 under each ablation, with weights renormalised over the five remaining criteria:

| Dropped criterion | Top-5 in order | Δ from baseline |
|---|---|---:|
| _baseline_ | ALCAM, uVCAM-1, uMCP-1, uNGAL, uPF4 | — |
| `effect_size` | ALCAM, uMCP-1, uNGAL, uVCAM-1, uKIM-1 | 1 of 5 changed |
| `replication` | ALCAM, uVCAM-1, uMCP-1, uNGAL, uPF4 | 0 of 5 changed |
| `sample_accessibility` | ALCAM, SII, uVCAM-1, uMCP-1, uNGAL | 1 of 5 changed |
| `lod_fit` | ALCAM, uVCAM-1, uMCP-1, uNGAL, uPF4 | 0 of 5 changed |
| `orthogonality` | ALCAM, uVCAM-1, uMCP-1, uNGAL, SII | 1 of 5 changed |
| `actionability` | ALCAM, uVCAM-1, uMCP-1, uNGAL, SII | 1 of 5 changed |

**All six ablations preserve at least four of the five baseline top-5 markers.** ALCAM stays at #1 in every ablation. The only position that ever moves is rank 5 — uPF4 (urinary platelet factor 4) gets bumped out by either uKIM-1 (when `effect_size` is dropped) or SII (when `sample_accessibility`, `orthogonality`, or `actionability` is dropped). Two ablations (`replication`, `lod_fit`) leave the baseline top-5 entirely unchanged.

**Translation.** The ranking is robust to any single-criterion disagreement; no criterion is doing all the work. Note that this was *not* always true: an earlier version of this ranking (before the Brunner et al. 2012 primary-source re-extraction during the Phase 3 audit) had two ablations flipping 3-or-more of the top-5. Re-anchoring uMCP-1, uVCAM-1, uPF4, uNGAL, and uKIM-1 on their primary cohort studies tightened the top-5 cluster considerably. That history is why the ranking now passes the robustness check comfortably — the Phase 1 corpus had to be cleaner first.

## What feeds into Phases 4 and 5

Phase 4 is the device-side catalog (transduction modalities — lateral-flow, microfluidic ELISA, electrochemical aptamer, etc.). Phase 5 matches markers to devices and produces ranked device-plus-panel proposals. The artefacts they should consume from this phase:

- `corpus/ranked_markers.csv` — full 47-marker ranking with per-criterion sub-scores.
- `corpus/loo_sweep.json` — top-5 under each ablation, machine-readable.
- `notes/scoring_rationale.md` — per-marker walkthrough, including the explicit comparison of why anti-C1q (rank 22) sits below ALCAM (rank 1) despite their having broadly comparable AUCs.
- The headline observation above: **the home-format constraint binds**. Phase 5's natural lead candidate is a multiplex urine cassette built around ALCAM plus two or three of {uVCAM-1, uMCP-1, uPF4, uKIM-1}; the natural backup, if no urine panel clears the analytical-sensitivity envelope in Phase 4, is a serum-side IFN-pathway readout (Galectin-9, or the Caltech sweat-patch platform repurposed away from CRP). See `notes/scoring_rationale.md` § Phase 3 revisions for the rationale.
