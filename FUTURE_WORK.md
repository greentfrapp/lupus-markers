---
id: 2026-05-06-lupus-markers
title: FUTURE_WORK — stretch directions for lupus home-monitoring
created: 2026-05-06
---

# Future work

The five-phase ROADMAP closes when the project has a ranked list of
≥5 device-plus-panel proposals (or a ranked list of analytical gaps).
Everything below is out-of-scope for that deliverable but worth
keeping on the radar for a follow-on phase.

- **Prospective small-cohort validation of the top-ranked
  device-plus-panel proposal.** The current ROADMAP stops at ranked
  proposals benchmarked against literature precedents. The natural
  next step is a pilot in a Hopkins-Lupus-Cohort- or SLICC-style
  longitudinal arm, scoring serial measurements against SLEDAI-2K /
  BILAG-2004 and DORIS / LLDAS transitions. Most relevant cohorts are
  application-gated (LANDSCAPE §4a) so the gating step is a
  collaboration agreement, not the assay itself.

- **Wearable, non-invasive analyte read-out for IFN-pathway
  surrogates.** The Caltech sweat-CRP patch (Tu et al., 2023) shows
  that a wearable inflammation patch is feasible, but CRP is the
  wrong analyte for SLE because type-I IFN suppresses hepatic CRP
  (Enocsson et al., 2021). A focused stretch project is to adapt the
  iontophoretic-extraction + on-patch graphene-aptamer platform to
  CXCL10 or Galectin-9 — both serum surrogates of IFN activity that
  do *not* suffer the CRP suppression artifact.

- **Pediatric-SLE Siglec-1 (CD169) miniaturisation.** von Stuckrad et
  al. 2020 establish monocyte CD169 as a same-day-responsive IFN-α
  readout in childhood SLE, but the assay is whole-blood flow
  cytometry and therefore not home-format. Microfluidic
  imaging-cytometry or bead-based capture from a finger-prick volume
  is a credible long-shot path to bringing this readout to the home.

- **Phase 3.5: SLEDAI-correlation analysis on GSE49454.** The
  Phase 3 in-silico audit closed on SLE-vs-healthy fold-change. The
  natural next slice is Spearman r per gene vs the SLEDAI annotation
  carried in the GSE49454 metadata (157 SLE samples, longitudinal),
  which would directly anchor the LANDSCAPE §3a r-value claims (Lee
  2019 CXCL10 r ≈ 0.29; Rodero 2020 IFNPS r ≈ 0.45 — currently
  `[UNVERIFIED]`). Out of scope for Phase 3 because Phase 4 / 5
  don't depend on it; in scope for the post-roadmap follow-on.

- **Multi-modal fusion with passive digital signals.** A device-only
  programme will eventually be benchmarked against (and could be
  combined with) the OASIS-style digital model (Jupe et al., 2023:
  ROC 0.74 non-flare / 0.67 flare under 10-fold CV). A late-stage
  fusion model — biomarker panel + activity / HRV / sleep — is a
  natural way to push past either modality alone, and avoids
  competing for the same patient time/attention as Mymee-style
  behavior-tracking apps.

- **Panel-format anti-dsDNA harmonisation across assay platforms.**
  Anti-dsDNA is a near-mandatory member of any SLE activity panel,
  but CIA and ELISA show only moderate agreement (Cronbach's α ≈ 0.57
  in Bizzaro et al., 2021). A home-format anti-dsDNA assay therefore
  needs an explicit harmonisation study against a chosen reference
  platform before it can be fielded — a piece of methodological work
  that none of the existing competitors (Exagen, Progentec) have
  publicly resolved.

- **FDA Biomarker Qualification Program submission for the top-ranked
  panel.** If Phase 5 produces a defensible ranking and Phase 3
  validates effect sizes on independent data, a longer-horizon stretch
  is to package the panel for the FDA's Biomarker Qualification
  Program (LANDSCAPE §4c) so it can serve as a regulatory-recognised
  SLE-activity biomarker rather than a device-only readout.

- **Lupus-nephritis-specific extension building on the urine-ALCAM
  precedent.** Stanley 2022 establishes a smartphone-read urine LFA
  for ALCAM at AUC 0.93 (active LN vs healthy) / 0.86 (active LN vs
  SLE without active LN). An obvious extension is a multiplex urine
  cassette adding MCP-1, NGAL, VCAM-1 and KIM-1 (Brunner et al.,
  2016; Soliman & Mohan, 2017) to push past single-marker performance
  for the LN-specific use case — a more targeted product than the
  whole-SLE flare device but with a clearer clinical decision it
  feeds.
