# Roadmap

This plan delivers the candidate's two coupled goals — a ranked,
literature-grounded list of circulating inflammatory markers for SLE
disease-activity monitoring, and a ranked set of at-home device
approaches built around a selected panel — in five escalating phases.
Foundational corpus and prioritization come first (phases 1–2), an
independent public-data check pressure-tests the prioritization
(phase 3), and the device side is layered on top once the analyte
target list is stable (phases 4–5).

## Phases

- [ ] **Phase 1 — Marker corpus assembly.** See [phase-1](./roadmap/phase-1.md).
      Success: machine-readable table of ≥30 candidate SLE markers with
      sample type, assay, reported effect-size vs SLEDAI/BILAG/flare,
      and citation, every row traceable to a primary source.
- [ ] **Phase 2 — Marker prioritization and ranking.** See [phase-2](./roadmap/phase-2.md).
      Success: reproducible multi-criteria score producing a defended
      top-10 ranking, with each criterion's weight justified from
      LANDSCAPE evidence, and a leave-one-criterion-out sweep that
      either keeps ≥3 of the top-5 stable or documents which weights
      the ordering hinges on.
- [ ] **Phase 3 — In-silico validation on public transcriptomics.** See [phase-3](./roadmap/phase-3.md).
      Success: independent re-derivation of effect-size estimates for
      mRNA-mappable top-ranked markers on ≥2 public GEO SLE cohorts,
      with agreement/disagreement vs literature explicitly tabulated.
- [ ] **Phase 4 — Device-approach catalog.** See [phase-4](./roadmap/phase-4.md).
      Success: structured catalog of ≥6 home-compatible transduction
      modalities with LoD, sample type, multiplex capacity, time-to-
      result, and cost, each anchored to a primary device paper or
      product spec.
- [ ] **Phase 5 — Panel × device matching and ranked proposals.** See [phase-5](./roadmap/phase-5.md).
      Success: ranked list of ≥3 concrete device-plus-panel proposals,
      each with explicit head-to-head comparison against the LANDSCAPE
      precedents (Stanley 2022 ALCAM lateral-flow, AUC 0.93 active LN
      vs healthy / 0.86 active LN vs SLE without active LN; Exagen
      AVISE Lupus, sensitivity 80% / specificity 86% at the Putterman
      2014 cutpoint (other Exagen-sponsored studies report different
      sens/spec pairs at different thresholds); Progentec aiSLE
      FRI, Munroe 2023 11-protein panel, OR ≈ 5.2 with max-sensitivity
      97% and max-specificity 98% at different cutoffs of the −30 to
      +30 score; OASIS digital, Jupe 2023, ROC 0.74 non-flare / 0.67
      flare under 10-fold CV). Pivot clause: if fewer than 3 pairs
      clear `meets-target` or `marginal` against the §3c LoD envelope,
      the deliverable instead names the analytical gap that blocks
      each top-ranked analyte and proposes the assay-development step
      (e.g. signal amplification, sample concentration) needed to
      close it — i.e. a ranked list of *gaps*, not proposals.

## Cross-phase notes

- **Parallelism.** Phase 4 (device-approach catalog) depends only on
  LANDSCAPE §1c/§2c, not on the marker corpus or its ranking. It can
  run in parallel with phases 2–3; the serial numbering reflects
  reading order, not a hard dependency. Phase 5 is the first phase
  that genuinely needs both branches.
- **Pivot points.** Phase 3 is the pivot for the marker side (revise
  the ranking if literature effect sizes do not replicate on GEO).
  Phase 5's success criterion now carries the pivot for the device
  side (fall back to a ranked-gaps deliverable if no pair clears the
  analytical envelope).
