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

- [x] **Phase 1 — Marker corpus assembly.** See [phase-1](./roadmap/phase-1.md).
      Success: machine-readable table of ≥30 candidate SLE markers with
      sample type, assay, reported effect-size vs SLEDAI/BILAG/flare,
      and citation, every row traceable to a primary source.
      Delivered: 49 rows / 46 distinct markers in `corpus/markers.{jsonl,csv}`,
      29 primary-source-verified + 20 marked unverified (Zhang 2024 snowball);
      `corpus/CORPUS_NOTES.md` captures shape, gaps, and 5 LANDSCAPE-vs-primary
      discrepancies (Liu→Akdogan, Brunner→Smith, vanDenHoogen→Matsuoka,
      Munroe FRI score range, Steiman SACQ).
- [x] **Phase 2 — Marker prioritization and ranking.** See [phase-2](./roadmap/phase-2.md).
      Success: reproducible multi-criteria score producing a defended
      top-10 ranking, with each criterion's weight justified from
      LANDSCAPE evidence, and a leave-one-criterion-out sweep that
      either keeps ≥3 of the top-5 stable or documents which weights
      the ordering hinges on.
- [x] **Phase 3 — In-silico validation on public transcriptomics.** See [phase-3](./roadmap/phase-3.md).
      Success: independent re-derivation of effect-size estimates for
      mRNA-mappable top-ranked markers on ≥2 public GEO SLE cohorts,
      with agreement/disagreement vs literature explicitly tabulated.
- [ ] **Phase 4 — Device-approach catalog.** See [phase-4](./roadmap/phase-4.md).
      Success: structured catalog of ≥6 home-compatible transduction
      modalities with LoD, sample type, multiplex capacity, time-to-
      result, and cost, each anchored to a primary device paper or
      product spec.
- [ ] **Phase 5 — Panel × device matching and ranked proposals.** See [phase-5](./roadmap/phase-5.md).
      Success: ranked list of ≥5 concrete device-plus-panel proposals,
      each with explicit head-to-head comparison against the LANDSCAPE
      precedents (Stanley 2022 ALCAM lateral-flow, AUC 0.93 active LN
      vs healthy / 0.86 active LN vs SLE without active LN; Exagen
      AVISE Lupus, sensitivity 80% / specificity 86% at the Putterman
      2014 cutpoint (other Exagen-sponsored studies report different
      sens/spec pairs at different thresholds); Progentec aiSLE
      FRI, Munroe 2023 11-protein panel, AUC 0.755, OR ≈ 5.0, with
      max-sensitivity 97% at the −6.4 cutoff and max-specificity 98%
      at the +9.0 cutoff of the −6.4 to +9.0 score;
      OASIS digital, Jupe 2023, ROC 0.74 non-flare / 0.67
      flare under 10-fold CV). Pivot clause: if fewer than 5 pairs
      clear `meets-target` or `marginal` against the §3c LoD envelope,
      the deliverable instead names the analytical gap that blocks
      each top-ranked analyte and proposes the assay-development step
      (e.g. signal amplification, sample concentration) needed to
      close it — i.e. a ranked list of *gaps*, not proposals.

## Pre-Phase-4 priorities

These two items came out of the Phase 3 in-silico audit. Neither is a
blocker for Phase 4 starting — the device-approach catalog depends only
on LANDSCAPE §1c/§2c, not on marker re-extraction or ranking. They're
documented here so they're not lost when the project picks Phase 4 up.

1. **Re-extract Brunner 2012 (PMC3381849) primary numbers for uMCP-1 /
   uNGAL / uKIM-1 / uVCAM-1.** **Done 2026-05-07.** Brunner 2012
   anchored uMCP-1 (AUC 0.82 for BAI ≥ 7, n=76); did not measure
   KIM-1 / VCAM-1 / ALCAM. Two additional primary sources brought in:
   **Soliman 2022** (PMC9204340, Front Immunol) for uVCAM-1 (AUC 0.88
   active-renal vs active-non-renal), uPF4 (AUC 0.78), and a second
   ALCAM cohort (AUC 0.83); **Yu 2020** (PLOS One) for uKIM-1 (AUC
   0.76 active vs inactive LN, n=154) and uNGAL (AUC 0.78 for
   treatment-response, n=154). Brunner 2012 separately reports uNGAL
   was **NULL for activity** in its biopsy cohort — uNGAL is a
   chronicity-panel component, not a standalone activity marker.
   **Net effect on Phase 2 ranking:** new top-5 is ALCAM (0.876,
   was 0.846), uVCAM-1 (0.770, jumped from #10), uMCP-1 (0.747,
   jumped from #9), uNGAL (0.723, dropped from #4 → #4 with weaker
   primary signal), uPF4 (0.693, jumped from #11). uKIM-1 fell from
   #2 to #6 because primary AUC 0.76 is lower than the
   Zhang-secondary AUC ~0.85 had implied. LOO robustness improved
   substantially: all six ablations now preserve ≥4 of top-5
   (vs 2 of 6 before). Full audit log in `corpus/CORPUS_NOTES.md`
   § Pre-Phase-4 corpus update.

2. **Phase 4's transduction catalog should specifically evaluate
   serum / capillary-blood POC platforms for the IFN-pathway proteins
   (Galectin-9, Siglec-1).** The Phase 3 audit found these had the
   strongest replicating biology in the corpus (3/3 series concordant
   for Galectin-9 in the larger cohorts; 2/3 for Siglec-1, with the
   third a probe-floor artefact). They ranked low in Phase 2 (#14 and
   #20) only because of the sample-accessibility weight against
   serum/whole-blood — *not* because of weak biology. If a credible
   serum or capillary-blood POC platform exists in the device
   landscape (e.g. miniaturised SPR readers, electrochemical aptamer
   biosensors, or finger-prick flow cytometry derivatives), these
   markers should re-enter the Phase 5 panel-matching with a higher
   accessibility floor.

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
