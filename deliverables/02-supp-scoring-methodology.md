# Phase 2 supplement — scoring methodology

## What this document is

This is the supplementary methodology document for the Phase 2 ranked-markers deliverable (`02-ranked-markers.md`). It specifies the multi-criteria score the ranking is built from — every weight, every lookup table, every penalty rule. Reading this should let you reproduce, audit, or critique any specific position in the ranking.

**This file is generated from the live scorer code** (`src/score_markers.py`). Run `uv run python src/render_supp_phase2_methodology.py` after any change to the weights or lookup tables. The code is the source of truth; this file is its rendered description.

**Suggested read order:**

1. The deliverable, `02-ranked-markers.md` — top-10 list and headline.
2. **This file** — exactly how the score is computed, with all the lookup tables in full.
3. `notes/scoring_rationale.md` — per-marker walkthrough, the explanation of why anti-C1q at rank 22 sits below ALCAM at rank 1 despite their broadly comparable AUCs, and the revisions made during the Phase 3 in-silico audit.
4. `src/score_markers.py` — the executable source. Includes a self-test on a 5-row toy corpus that runs at every invocation as a regression guard.

## What the score is calibrated for

The single most consequential design decision in this metric is the use case it targets: **at-home, repeat, longitudinal monitoring of lupus disease activity.** That's the question the README sets out: a patient with systemic lupus erythematosus (SLE), at home, using a device repeatedly to track their own disease.

The score is *not* calibrated for two adjacent use cases where excellent products already exist:

- **One-shot diagnosis** — "is this person's symptoms lupus, or something else?" Exagen's AVISE Lupus already does this with venous blood and a 10-marker panel.
- **Single-visit flare risk-stratification with venous draw** — "this patient is in clinic today; what's their flare risk for the next 12 weeks?" Progentec's aiSLE Flare Risk Index (FRI) already does this with an 11-protein plasma panel.

**Why this matters for reading the ranking.** Serum and plasma analytes are systematically penalised on `sample_accessibility` even when their effect-size literature is strong, because a venous draw at home is the friction point this project is designed around. If the use case is re-framed (e.g. "predict 12-week flare from a single phlebotomy visit at month-3 of therapy"), the weights change — markers like BLyS and BAFF (the B-cell-axis cytokines that drive belimumab response) would rank far higher under that re-framing. **The ranking is not portable between use cases without re-tuning the score.**

## The six criteria

Each criterion is a function from the corpus row(s) for a marker to a score in [0, 1]. The total score is the weighted sum across all six. Weights are normalised to 1.0.

| Criterion | Weight | What it measures |
|---|---:|---|
| `effect_size` | 0.30 | How strong is the published association between this marker and lupus disease activity? Mapped to [0, 1] from whatever statistic the source paper reports — Spearman correlation, area under the ROC curve (AUC), sensitivity-specificity pair, or odds ratio. Larger absolute effect → higher score. |
| `sample_accessibility` | 0.20 | How easy is it to collect the sample at home, without a phlebotomist? Urine and sweat are easy (1.00); a venous draw is hard (0.40). Encodes the project's home-monitoring framing — markers that need a venous draw at home are down-weighted. |
| `lod_fit` | 0.15 | Could a home-format assay actually detect this marker at the concentration it sits at in the body? CRP at milligrams per litre is easy; serum cytokines at picograms per millilitre are hard. Curated per marker; reflects whether published device platforms can plausibly hit the required limit of detection (LoD). |
| `orthogonality` | 0.15 | Does this marker tell you something *new*, beyond the complement-and-anti-dsDNA panel that doctors already order? C3, C4, and anti-dsDNA themselves score near zero (they ARE the standard). Markers tapping different biology — interferon pathway, B-cell axis, kidney injury — score higher. |
| `actionability` | 0.10 | Does monitoring this marker change a treatment decision? Higher when the marker maps to an approved drug (e.g. BLyS / BAFF, the B-cell-activating factor → belimumab; the type-I interferon signature → anifrolumab). Modest weight — actionability is a downstream clinical-pull argument, not evidence that the marker tracks activity. |
| `replication` | 0.10 | How many independent published cohorts have reported the marker? Low weight because the corpus is biased toward meta-analyses, which already pool replication internally — counting cohorts again at this stage would double-count. |

Sum of weights: **1.00**.

### Why these weights specifically

The six numbers above didn't come from a parameter sweep — they were chosen by reasoning about what the project's framing implies. Each justification is anchored to evidence in the LANDSCAPE document, which is the project's literature review.

- **`effect_size` (0.30).** Highest weight (0.30). The whole question of which marker is *informative* about disease activity lives here. Without an effect-size signal, no other criterion matters.
- **`sample_accessibility` (0.20).** Second-highest (0.20). The README explicitly defines the project as home monitoring, so a marker that needs a venous draw is fighting the use case. The two LANDSCAPE-cited device precedents (Stanley 2022's urine-ALCAM smartphone lateral-flow; Tu 2023's Caltech sweat patch) are cited exactly because they sidestep the venous-draw problem.
- **`lod_fit` (0.15).** 0.15. The LANDSCAPE document's section §3c specifies the limit-of-detection envelope each analyte's home assay would need to hit (e.g. CRP needs sub-mg/L resolution; CXCL10 needs LoD ≤ 50 pg/mL). This criterion binds Phase 2 to those envelopes before Phase 5 has to.
- **`orthogonality` (0.15).** 0.15. The serologically-active-clinically-quiescent (SACQ) literature and the Petri 2013 belimumab post-hoc already document what serial C3 + anti-dsDNA can do. A new panel only justifies its existence by adding signal beyond that baseline.
- **`actionability` (0.10).** 0.10. Vital et al. 2022 (anifrolumab + interferon gene signature) and Petri 2013 (belimumab + BAFF) provide the therapy linkages. Weight is kept modest because actionability is a clinical-pull argument — useful for prioritising which real markers to monitor first — but it's not direct evidence that the marker tracks activity.
- **`replication` (0.10).** Lowest (0.10). Most corpus rows come from meta-analyses (e.g. Lee 2019 on CXCL10 / IP-10, pooled across 7 cohorts; Yin 2012 on anti-C1q, pooled across 25). Re-counting cohorts at the row level would double-count. Kept non-zero so that single-cohort entries — Akdogan 2024's SII finding, Munroe 2023's FRI panel — don't read as identically supported as those meta-analytic ones.

## How rows are aggregated to one record per marker

The Phase 1 corpus has multiple rows per marker. For example, CXCL10 (also called IP-10, a chemokine induced by interferon) has both a serum-vs-SLEDAI row and a urine-vs-renal-SLEDAI row from the same Lee 2019 meta-analysis. Before scoring, the scorer collapses to one record per canonical marker name. Three rules govern the collapse:

- **Primary row** = the row with the highest effect-size strength among the marker's rows. Verified rows (those whose effect_value was confirmed against the cited URL) are preferred over unverified rows of equal strength. The primary row's `effect_metric`, `effect_value`, `comparator`, and citation propagate through to the ranked output, so a reader of `corpus/ranked_markers.csv` can see exactly which evidence the score used.
- **Best sample type** = the most home-deployable sample type seen across *any* of the marker's rows. So a marker with both serum and urine evidence inherits the urine accessibility score (1.00), not the serum one (0.40). This rewards markers with multiple sample-type options.
- **Replication count** = number of distinct citations (`citation_key` values) across all rows for the marker. A marker with two rows from the same meta-analysis counts once, not twice.

## Mapping each effect-size statistic to a [0, 1] score

The corpus stores effect values as verbatim strings from primary sources, preserving the original units, confidence intervals, and multi-cohort ranges (e.g. `"AUC 0.93 (95% CI 0.85–0.98)"`). The scorer parses each row's `effect_metric` field and applies the corresponding rule:

| Effect metric | Mapping rule | Rationale |
|---|---|---|
| `spearman-r`, `pearson-r` | `\|r\|` directly | Correlation already lives in [0, 1] in absolute value. |
| `auc` | `(AUC − 0.5) × 2` | AUC of 0.5 = chance = 0; AUC of 1.0 = perfect = 1.0. Linear in between. |
| `sensitivity-specificity-pair` | Youden's J = sens + spec − 1 | The standard "how much better than random" summary; ranges [-1, 1]; clipped to [0, 1]. |
| `odds-ratio` | `(OR − 1) / 4`, saturating at OR ≥ 5 → 1.0 | OR of 1 = no effect = 0; OR of 5 maps to 1.0. Saturating because OR has no upper bound and would otherwise dominate the score. |
| `standardized-mean-difference` | `\|SMD\|`, clipped to [0, 1] | Cohen's d of 1.0 is a "large" effect by convention. |
| `qualitative` | 0.30 (fixed) | Direction known but no numeric magnitude; given a modest non-zero score so direction-known markers don't disappear. |
| other (`hazard-ratio`, `fold-change`, …) | heuristic per the source code | Edge-case metrics — see `parse_effect_strength` in `src/score_markers.py`. |

These mappings are deliberately rough. They treat AUC, Spearman r, and OR as commensurable, which they aren't exactly. The leave-one-criterion-out (LOO) sweep below is the diagnostic that exposes how much the ranking depends on this approximation.

### Replication score table

Replication score is a step function of the number of distinct primary citations for the marker:

| Distinct citations | Score |
|---:|---:|
| 1 | 0.30 |
| 2 | 0.60 |
| 3 | 0.85 |
| ≥ 4 | 1.00 |

### Sample-accessibility lookup

| Entry | Score |
|---|---:|
| sweat | 1.00 |
| urine | 1.00 |
| interstitial-fluid | 0.85 |
| saliva | 0.85 |
| whole-blood | 0.50 |
| plasma | 0.40 |
| serum | 0.40 |
| pbmc | 0.15 |

## The three per-marker curated lookups

Three of the six criteria — `lod_fit`, `orthogonality`, and `actionability` — use lookup tables keyed off the canonical marker name. These encode reviewer judgement that the corpus row alone does not capture. For example, the corpus tells you that SII (the systemic immune-inflammation index) is computed from a complete blood count; it does not tell you that an automated CBC machine is already a routine consumer-adjacent technology, which makes its `lod_fit` score 1.00. That "already-available technology" judgement lives in the lookup table.

Every lookup has an explicit default for any marker not listed, so a reader can see exactly what was assumed for any marker — including markers added to the corpus after the lookup was built.

### LoD-fit lookup

Default for any entry not listed below: **0.50**.

| Entry | Score |
|---|---:|
| NLR | 1.00 |
| PLR | 1.00 |
| SII | 1.00 |
| ALCAM | 0.95 |
| CRP | 0.85 |
| uMCP-1 | 0.85 |
| uNGAL | 0.85 |
| urinary transferrin | 0.85 |
| uVCAM-1 | 0.80 |
| urinary AGP | 0.80 |
| urinary ceruloplasmin | 0.80 |
| uKIM-1 | 0.75 |
| uPF4 | 0.75 |
| urinary LPGDS | 0.75 |
| C3 | 0.70 |
| C4 | 0.70 |
| anti-C1q | 0.70 |
| anti-Ro/SSA | 0.70 |
| anti-Sm | 0.70 |
| anti-dsDNA | 0.70 |
| usCD163 | 0.70 |
| C3-C4-anti-dsDNA-fluctuation | 0.60 |
| anti-GAPDH | 0.60 |
| BLyS | 0.55 |
| Galectin-9 | 0.55 |
| OPN | 0.55 |
| APRIL | 0.50 |
| IGBP1 | 0.50 |
| TNFRI | 0.50 |
| TNFRII | 0.50 |
| CXCL10 | 0.45 |
| HMGB1 | 0.45 |
| IL-6 | 0.40 |
| MCP-1 | 0.40 |
| MIG | 0.40 |
| aiSLE-FRI-11 | 0.40 |
| sCD137 | 0.40 |
| sPD-1 | 0.40 |
| TNF-alpha | 0.35 |
| IFN-gamma | 0.30 |
| IL-10 | 0.30 |
| IL-17A | 0.30 |
| Siglec-1 | 0.30 |
| CD56bright NK ratio | 0.20 |
| EPSTI1 | 0.20 |
| MX2 | 0.20 |

### Orthogonality lookup

Default for any entry not listed below: **0.55**.

| Entry | Score |
|---|---:|
| CXCL10 | 1.00 |
| EPSTI1 | 1.00 |
| Galectin-9 | 1.00 |
| MX2 | 1.00 |
| Siglec-1 | 1.00 |
| IFN-gamma | 0.95 |
| MIG | 0.95 |
| ALCAM | 0.90 |
| APRIL | 0.85 |
| BLyS | 0.85 |
| MCP-1 | 0.85 |
| uKIM-1 | 0.85 |
| uMCP-1 | 0.85 |
| uNGAL | 0.85 |
| uPF4 | 0.85 |
| uVCAM-1 | 0.85 |
| usCD163 | 0.85 |
| urinary AGP | 0.80 |
| urinary LPGDS | 0.80 |
| urinary ceruloplasmin | 0.80 |
| urinary transferrin | 0.80 |
| IGBP1 | 0.75 |
| IL-17A | 0.75 |
| IL-6 | 0.75 |
| TNFRI | 0.75 |
| TNFRII | 0.75 |
| aiSLE-FRI-11 | 0.75 |
| sCD137 | 0.75 |
| sPD-1 | 0.75 |
| HMGB1 | 0.70 |
| IL-10 | 0.70 |
| NLR | 0.70 |
| OPN | 0.70 |
| PLR | 0.70 |
| SII | 0.70 |
| TNF-alpha | 0.70 |
| CD56bright NK ratio | 0.65 |
| anti-C1q | 0.55 |
| anti-GAPDH | 0.55 |
| anti-Ro/SSA | 0.50 |
| anti-Sm | 0.50 |
| CRP | 0.40 |
| C3-C4-anti-dsDNA-fluctuation | 0.10 |
| C3 | 0.05 |
| C4 | 0.05 |
| anti-dsDNA | 0.05 |

### Actionability lookup

Default for any entry not listed below: **0.45**.

| Entry | Score |
|---|---:|
| BLyS | 1.00 |
| Siglec-1 | 0.95 |
| APRIL | 0.85 |
| CXCL10 | 0.85 |
| Galectin-9 | 0.85 |
| MX2 | 0.85 |
| aiSLE-FRI-11 | 0.85 |
| ALCAM | 0.80 |
| EPSTI1 | 0.80 |
| IFN-gamma | 0.80 |
| MIG | 0.80 |
| C3 | 0.70 |
| C4 | 0.70 |
| anti-dsDNA | 0.70 |
| uMCP-1 | 0.70 |
| uNGAL | 0.70 |
| C3-C4-anti-dsDNA-fluctuation | 0.65 |
| uKIM-1 | 0.65 |
| uVCAM-1 | 0.65 |
| IL-17A | 0.60 |
| IL-6 | 0.60 |
| anti-C1q | 0.60 |
| MCP-1 | 0.55 |
| uPF4 | 0.55 |
| urinary AGP | 0.55 |
| urinary ceruloplasmin | 0.55 |
| urinary transferrin | 0.55 |
| usCD163 | 0.55 |
| IGBP1 | 0.50 |
| urinary LPGDS | 0.50 |
| HMGB1 | 0.45 |
| IL-10 | 0.45 |
| OPN | 0.45 |
| TNF-alpha | 0.45 |
| TNFRI | 0.45 |
| TNFRII | 0.45 |
| CD56bright NK ratio | 0.40 |
| CRP | 0.40 |
| sCD137 | 0.40 |
| sPD-1 | 0.40 |
| anti-Ro/SSA | 0.35 |
| anti-Sm | 0.35 |
| NLR | 0.30 |
| PLR | 0.30 |
| SII | 0.30 |
| anti-GAPDH | 0.30 |

## Two penalties applied during scoring

**Panel-component down-weight (× 0.6).** Some corpus rows report panel-level performance and assign the same number to every panel member. For example, Smith et al. 2016 report a combined-panel AUC of 0.949 for active lupus nephritis, but they do not break out per-marker single-marker AUCs for the four panel members (transferrin, α1-acid-glycoprotein, ceruloplasmin, lipocalin-like prostaglandin-D synthase). Without a correction, each of the four would inherit the AUC 0.949 figure as if it were its own performance. The scorer multiplies by 0.6 whenever a row's `effect_value` string contains `"panel member"`, `"FRI-11 component"`, or `"as panel member"`. The same correction applies to the 11 components of the Munroe 2023 FRI panel.

**Unverified-row penalty (× 0.7).** During Phase 1, some rows were added by snowballing from the Zhang 2024 SLE-biomarkers scoping review without re-extraction from the upstream primary cohort study. Those rows carry `unverified=True`. If a marker's primary row (its highest-strength row) is unverified, its effect-size strength is scaled down by 0.7 in scoring. This reflects lower confidence in the *magnitude* of the reported number, not the *direction* — verified primary papers may report different numbers, and the penalty acknowledges that uncertainty. Five urinary markers had this penalty lifted during the Phase 3 audit when their primary cohort sources were recovered (uMCP-1, uVCAM-1, uPF4, uKIM-1, uNGAL).

## Leave-one-criterion-out (LOO) sensitivity sweep

**The question this answers:** if a reader disagrees with one of the six criteria, does the whole ranking fall apart? Or is the headline robust to single-criterion disagreements?

**The procedure.** For each criterion in turn, the scorer drops it from the score, redistributes its weight evenly across the remaining five (so the weights still sum to 1.0), and re-runs the ranking. That gives seven runs total — the baseline and one ablation per criterion. The top-5 under each ablation is recorded in `corpus/loo_sweep.json`. The deliverable shows the table.

**Reading the result.** If dropping a criterion barely changes the top-5, that criterion was not load-bearing — the ranking did not really depend on it. If dropping it flips most of the top-5, the ranking hinges on that criterion.

**Phase 2 success criterion (from `roadmap/phase-2.md`):** the top-5 changes by ≤ 2 positions under each ablation, *or* the rationale file documents which weights the ordering hinges on. The post-Brunner-2012-re-extraction ranking passes the bar comfortably — every ablation preserves at least 4 of 5 baseline positions.

**Limitation: pairs are not tested.** The LOO procedure varies one criterion at a time. Two criteria *together* could be jointly load-bearing even when neither alone is. A pair-wise sweep (15 pair-ablations + 6 single-ablations + 1 baseline = 22 runs) would be the next-step robustness check; not run here because the marginal information was judged not worth the complexity.

**Run the sweep with** `uv run python src/score_markers.py --loo`. Output is `corpus/loo_sweep.json`.

## Where this metric breaks down

The four weaknesses below are listed so that a reader who disagrees with the ranking can see the exact lever they'd want to pull. Knowing which assumptions are doing the work is more useful than knowing the headline.

**1. The three curated lookups are reviewer judgements, not data.** The `lod_fit`, `orthogonality`, and `actionability` tables in this document make those judgements explicit, which is the best one can do for criteria that aren't directly measurable from corpus rows alone. A reader who scores Galectin-9's `lod_fit` at 0.75 instead of 0.55 — on the grounds that miniaturised surface plasmon resonance has demonstrated relevant LoDs — would see Galectin-9 jump several positions. Editing the table is one line of code.

**2. The effect-size mapping treats different statistics as commensurable.** A Spearman r of 0.5 in a longitudinal cohort is not exactly equivalent to an AUC of 0.75 in a small case-control. The mapping table above is deliberately rough. The LOO sweep is the diagnostic that exposes how much the ranking depends on this approximation.

**3. The panel-component down-weight is a flat 0.6×.** A more nuanced version would back out per-component contributions from the panel's published betas. That is flagged in `notes/scoring_rationale.md` as a Phase 5 prerequisite for the Munroe 2023 FRI-11 panel specifically — 11 cytokines all currently down-weighted by the same factor even though their underlying contributions to the panel score differ.

**4. The use-case framing is global.** As discussed in the "What the score is calibrated for" section above, changing the project framing from home-monitoring to phlebotomy-clinic monitoring would invalidate the `sample_accessibility` weighting entirely. The metric is not portable between use cases without re-tuning.

## File index

- `src/score_markers.py` — executable source of truth: weights, lookups, aggregation, LOO sweep, self-test.
- `src/render_supp_phase2_methodology.py` — generator for this document; imports from `score_markers.py`.
- `corpus/ranked_markers.csv` — full 47-marker ranking with per-criterion sub-scores for every marker.
- `corpus/loo_sweep.json` — top-5 under each LOO ablation.
- `notes/scoring_rationale.md` — per-marker walkthrough; the explicit anti-C1q-vs-ALCAM comparison; revisions from the Phase 3 in-silico audit.
- `deliverables/02-ranked-markers.md` — the top-10 deliverable that this supplement supports.
