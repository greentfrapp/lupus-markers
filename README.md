---
id: 2026-05-06-lupus-markers
title: At-home device for lupus monitoring with circulating biomarkers
created: 2026-05-06
---

# At-home circulating-biomarker monitoring for SLE

## Research question

Which circulating inflammatory biomarkers track SLE disease activity
well enough to be clinically meaningful, and which at-home device
modalities can measure a chosen panel of those markers within the
analytical envelope clinical use would require?

## What success looks like

The project succeeds when, end to end, it has produced:

- A machine-readable table of **≥30 candidate SLE markers** with
  sample type, assay, reported effect-size vs SLEDAI/BILAG/flare, and
  a primary-source citation per row.
- A **defended top-10 ranking** from a reproducible multi-criteria
  score, with a leave-one-criterion-out sweep showing ≥3 of the
  top-5 stay stable (or documenting which weights the ordering hinges
  on).
- An **independent re-derivation** of effect sizes for mRNA-mappable
  top-ranked markers on ≥2 public GEO SLE cohorts, with literature
  agreement tabulated.
- A **structured catalog of ≥6 home-compatible transduction
  modalities** (LoD, sample type, multiplex capacity, time-to-result,
  cost), each anchored to a primary paper or product spec.
- A **ranked list of ≥5 concrete device-plus-panel proposals** with
  explicit head-to-head comparison against the established
  precedents — Stanley 2022 urine-ALCAM lateral-flow (AUC 0.93 active
  LN vs healthy; 0.86 vs SLE without active LN), Exagen AVISE Lupus
  (sensitivity 80% / specificity 86% at the Putterman 2014 cutpoint),
  Progentec aiSLE FRI (Munroe 2023, 11-protein panel, AUC 0.755,
  OR ≈ 5.0; max sensitivity 97% at the −6.4 cutoff and max
  specificity 98% at the +9.0 cutoff of the −6.4 to +9.0 score),
  and OASIS digital (Jupe 2023, ROC 0.74 non-flare
  / 0.67 flare under 10-fold CV). If fewer than five pairs clear the
  analytical envelope, the deliverable instead names the assay gap
  blocking each top-ranked analyte and proposes the development step
  needed to close it.

Each of the items above should be presented in a corresponding well-
formatted markdown file in the deliverables/ folder.

## Approach

The work proceeds in five phases. Phase 1 assembles a primary-source
marker corpus seeded from recent reviews (Zhang 2024, Weinstein 2023)
and individual disease-activity studies. Phase 2 condenses the corpus
into a ranked top-10 via a multi-criteria score whose weights are
justified from the LANDSCAPE evidence. Phase 3 pressure-tests that
ranking by independently re-deriving effect sizes for mRNA-mappable
markers on public GEO SLE transcriptomes — this is the marker-side
pivot point. Phase 4 (which can run in parallel from the start, since
it depends only on the device-side LANDSCAPE) catalogs ≥6 home-
compatible transduction modalities with their analytical envelopes.
Phase 5 matches panels to devices and produces ranked
device-plus-panel proposals benchmarked against the named precedents,
or — if no pair clears the §3c LoD envelope — pivots to a ranked list
of analytical gaps and the assay-development steps needed to close
them.

## Other documents in this project

- **[LANDSCAPE.md](./LANDSCAPE.md)** — survey of related work,
  competitor panels and devices, target benchmarks (effect sizes,
  device AUCs, analytical sensitivity envelopes), and data sources.
- **[ROADMAP.md](./ROADMAP.md)** — the five phases above, with
  per-phase success criteria and pivot rules; phase detail in
  `roadmap/phase-{1..5}.md`.
- **[FUTURE_WORK.md](./FUTURE_WORK.md)** — stretch directions and
  open questions for after the current roadmap closes.
