# Phase 4 — Device-approach catalog

## Goal

Build a structured catalog of at-home / point-of-care transduction
modalities for inflammatory protein and antibody analytes, capturing
the analytical envelope (LoD, dynamic range, sample type and volume,
multiplex capacity, time-to-result, manufacturability, approximate
cost) of each. This phase deliberately precedes panel-device matching
(phase 5): we cannot rank "device approaches for the panel" until we
have a comparable spec for each candidate device approach. The
LANDSCAPE §1c / §2c precedents are the seeds, plus the broader
review literature on POC immunoassay platforms.

## Success criteria

- `corpus/devices.csv` with ≥6 distinct modalities, each row carrying:
  `modality`, `representative_paper_or_product`,
  `sample_type` (capillary blood / serum / urine / sweat /
  interstitial fluid), `sample_volume_uL`, `analyte_class`
  (protein / antibody / nucleic-acid / cellular), `LoD_typical`,
  `dynamic_range`, `multiplex_capacity`, `time_to_result_min`,
  `readout` (smartphone / dedicated reader / wearable),
  `cost_band` (low/medium/high), `regulatory_path`
  (CLIA-waived / OTC / IVD-class), `citation_url`.
- Modalities cover at minimum: lateral-flow + smartphone imaging
  (Stanley 2022, ALCAM); electrochemical impedance immunosensor
  (Wisniewski 2017, VCAM-1); wearable iontophoretic sweat
  immunosensor (Tu 2023, CRP); microfluidic / vertical-flow ELISA
  (Bhuiyan 2024 review); electrochemical aptamer biosensor (E-AB);
  multiplex bead / chip immunoassay miniaturised for POC (e.g.
  Simoa / Luminex-class miniaturisation).
- Every numeric envelope value (LoD, volume, time-to-result) is
  traceable to a primary source — no rough memory figures.

## Tasks

- [ ] Task: Spec the device-catalog schema in
      `src/device_schema.py` (mirror of phase-1 schema discipline).
      Validation passes when ≥3 hand-written rows round-trip through
      the schema and the controlled vocabularies (`modality`,
      `analyte_class`, `regulatory_path`) are enumerated. Done when
      schema and validator are committed.
- [ ] Task: Populate the catalog from LANDSCAPE §1c/§2c precedents:
      Stanley 2022 ALCAM lateral-flow, Wisniewski 2017 VCAM-1
      impedance, Tu 2023 sweat-CRP wearable, Bhuiyan 2024 RSC review
      (which surveys multiple POC formats — extract one row per
      format, each with its own primary source). For each row,
      WebFetch the primary paper to confirm the LoD/volume/time
      figures. Done when ≥6 catalog rows are present and validated.
- [ ] Task: For each modality, also note its limits-of-applicability
      to the analyte classes that dominate phase 2's top-10 — e.g.
      lateral-flow is well-suited to urinary protein analytes
      (ALCAM, MCP-1, NGAL) but ill-suited to whole-blood flow
      cytometry analytes (Siglec-1/CD169 surface expression).
      Append a brief `notes/device_catalog_notes.md` summarising
      these constraints, since phase 5 will need them as filters.
- [ ] Task: Identify and explicitly mark modalities that *do not*
      have a credible at-home form factor today (e.g. flow cytometry
      for Siglec-1, cell-based CB-CAPs as in Exagen AVISE). These
      are catalog rows tagged `at_home_feasible=false` so phase 5
      can exclude them or flag them as research-only.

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
    "title": "Development and validation of an impedance biosensor for point-of-care detection of vascular cell adhesion molecule-1 toward lupus diagnostics",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5583674/",
    "authors": "Wisniewski et al.",
    "year": 2017,
    "venue": "Future Science OA"
  },
  {
    "title": "A wireless patch for the monitoring of C-reactive protein in sweat",
    "url": "https://www.nature.com/articles/s41551-023-01059-5",
    "authors": "Tu et al.",
    "year": 2023,
    "venue": "Nature Biomedical Engineering"
  },
  {
    "title": "Portable microfluidic immunoassay platform for the detection of inflammatory protein biomarkers",
    "url": "https://pubs.rsc.org/en/content/articlehtml/2024/sd/d3sd00258f",
    "authors": "Bhuiyan et al.",
    "year": 2024,
    "venue": "Sensors & Diagnostics (RSC)"
  },
  {
    "title": "SIGLEC1 (CD169) is a sensitive biomarker for the deterioration of the clinical course in childhood systemic lupus erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7684796/",
    "authors": "von Stuckrad et al.",
    "year": 2020,
    "venue": "Lupus"
  }
]
```
