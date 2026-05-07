---
id: 2026-05-06-lupus-markers
title: LANDSCAPE — At-home device for lupus monitoring with circulating biomarkers
created: 2026-05-06
---

# Landscape: at-home circulating-biomarker monitoring for SLE

This survey covers two coupled questions that the project must answer:

1. Which circulating inflammatory biomarkers actually track systemic
   lupus erythematosus (SLE) disease activity well enough that a
   home-monitoring device built around them would be clinically
   meaningful?
2. What does the device-side prior art look like — what panels,
   sample types (blood, urine, sweat, interstitial fluid), and
   transduction methods are already in trials, on the market, or
   demonstrated as proofs-of-concept?

Both questions have substantial existing literature; the open
opportunity is in the *intersection* (a panel that is both
disease-activity-informative and home-measurable).

---

## 1. Related work

### 1a. Reviews mapping circulating biomarkers of SLE activity

- **Zhang et al., 2024 — "Biomarkers for systemic lupus erythematosus:
  A scoping review"**, *Immunity, Inflammation and Disease*. Recent
  scoping review consolidating cytokine, autoantibody, complement, and
  interferon-pathway markers used (or proposed) for SLE diagnosis,
  activity, and prognosis. Useful as a starting bibliography for the
  project's panel triage.
  https://onlinelibrary.wiley.com/doi/10.1002/iid3.70022 ·
  https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/

- **Arora et al., 2020 — "Measures of Adult Systemic Lupus
  Erythematosus: Disease Activity and Damage"**, *Arthritis Care &
  Research*. Anchors the clinical end-points (SLEDAI-2K, BILAG-2004,
  PGA, SRI) any biomarker panel must correlate with.
  https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/acr.24221

- **EULAR recommendations for the management of SLE: 2023 update**
  (Fanouriakis et al., *Annals of the Rheumatic Diseases*, 2024).
  Establishes the treat-to-target framing (DORIS remission / LLDAS)
  that home monitoring would feed into.
  https://ard.eular.org/article/S0003-4967(24)00386-8/fulltext

### 1b. Specific markers with disease-activity correlation

- **Rose et al., 2021 — "The baseline interferon signature predicts
  disease severity over the subsequent 5 years in SLE"**, *Arthritis
  Research & Therapy*. Anchors the type-I IFN gene/protein signature
  as a prognostic stratifier rather than a same-day flare meter.
  https://link.springer.com/article/10.1186/s13075-021-02414-0

- **Lee et al., 2019 — "Interferon-Inducible Protein 10 (IP-10/CXCL10)
  and Disease Activity in SLE and Lupus Nephritis: A Systematic Review
  and Meta-Analysis"**, *Cells*. Reports pooled Spearman r ≈ 0.29
  between serum IP-10 and SLEDAI; urine IP-10 correlates with renal
  SLEDAI (also r ≈ 0.29). Concrete effect-size benchmark for new
  panels.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6801540/

- **van den Hoogen et al., 2018 — "Galectin-9 is an easy to measure
  biomarker for the interferon signature in systemic lupus
  erythematosus and antiphospholipid syndrome"**, *Annals of the
  Rheumatic Diseases* 77(12):1810–1814 (PMID 30185417). Serum
  Galectin-9 correlated with the IFN gene score at **r = 0.70**
  (p < 0.001) and detected the IFN signature with **AUC 0.86**, vs
  AUC 0.70 for anti-dsDNA, AUC 0.70 for C3 and AUC 0.78 for C4 in
  the same cohort (n = 148). Anchors Gal-9 as a serum proxy for
  type-I IFN activity, easier to measure than gene expression —
  relevant if the home device must avoid mRNA assays. (PMC6984724,
  *PLOS ONE* 2020 — previously cited under "van den Hoogen 2020" — is
  in fact Matsuoka et al. 2020, a separate cohort reporting Gal-9
  vs SLEDAI-2K r = 0.47 in n = 58 recent-onset SLE; corrected here
  during Phase 1 audit.)
  https://pubmed.ncbi.nlm.nih.gov/30185417/

- **Weinstein et al., 2023 — "Complement as a Biomarker for Systemic
  Lupus Erythematosus"**, *Biomedicines* (review). Synthesises the
  Japanese SACQ-SLE longitudinal work: combined progressive C3↓ +
  anti-dsDNA↑ reaches **specificity 97.8%**, while progressive C4↓
  *or* anti-dsDNA↑ reaches **sensitivity 71.0%** for relapse — the
  canonical complement-based baseline a new panel must beat. The
  97.8% / 71.0% pair is from **Miyawaki et al. 2018**, *Lupus*
  (PMID 30309286), not Steiman et al. 2010 as the previous draft of
  this LANDSCAPE attributed (Phase 1 audit correction). Steiman et
  al. 2010 is a separate Toronto SACQ paper whose abstract reports
  the *opposite* finding — that fluctuations in anti-dsDNA or
  complement did NOT predict flare in their 56-patient SACQ subgroup
  (median SACQ duration 158 weeks). Both Toronto and Japanese cohorts
  must be quoted side-by-side, not collapsed.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC9953581/ ·
  https://pubmed.ncbi.nlm.nih.gov/30309286/ ·
  https://pubmed.ncbi.nlm.nih.gov/20595281/

- **Akdogan & Melikoglu, 2024 — "A potential biomarker of disease
  activity in systemic lupus erythematosus, systemic immune-
  inflammation index"**, *Northern Clinics of Istanbul*
  (PMC11095327). Case-control (68 SLE / 69 controls) reporting
  **SII AUC 0.930** at cutoff 681.3 (sens 77% / spec 76%) and
  **r = 0.698** (p = 0.01) between SII and SLEDAI. Earlier drafts
  of this LANDSCAPE attributed the same PMC ID to "Liu et al. 2024"
  with NLR/SII AUC ≈ 0.96/0.963; that attribution was incorrect
  (Phase 1 audit). The 0.96/0.963 figures may come from a separate
  Liu-authored 2024 paper not yet located. The wider SII-in-SLE
  literature reports AUC ≈ 0.7–0.85 vs SLEDAI activity, making the
  Akdogan 0.930 figure a credible upper-end *single-cohort* baseline
  rather than meta-analytic SOTA.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC11095327/

- **Stohl et al., 2004 — "Inverse association between circulating
  APRIL levels and serological/clinical disease activity in patients
  with systemic lupus erythematosus"**, *Annals of the Rheumatic
  Diseases* 63(9):1096–1103. Longitudinal SLE cohort (n = 68, median
  follow-up 369 days) reporting APRIL inversely correlated with
  anti-dsDNA titres and SLEDAI; BAFF (BLyS) showed the opposite
  pattern. Anchors the inverse-APRIL claim. Broader BAFF/APRIL
  therapeutic context is reviewed in Samy et al. 2017, *International
  Reviews of Immunology*. Serum BAFF correlates with worsening SLE
  activity and predicts mild-to-moderate flares; the quantitative
  baseline-BLyS ≥ 2 ng/mL cutoff is anchored to the primary Petri et
  al. 2013, *Arthritis & Rheumatism* 65(8):2143–53 post-hoc of the
  BLISS-52 / BLISS-76 placebo arms, which identified BLyS ≥ 2 ng/mL as
  an independent flare predictor on 2 of 3 flare indices at week 52
  (multivariate analysis). The literature is mixed — some series find
  no clean BAFF–SLEDAI correlation — but BAFF is therapeutically
  actionable (belimumab) and is therefore a panel candidate worth
  flagging despite the mixed-evidence caveat.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC1755113/ ·
  https://pubmed.ncbi.nlm.nih.gov/15308519/ ·
  https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/art.37995 ·
  https://www.tandfonline.com/doi/full/10.1080/08830185.2016.1276903

- **Yin et al., 2012 — "Diagnostic value of serum anti-C1q antibodies
  in patients with lupus nephritis: a meta-analysis"**, *Lupus*.
  Pooled across 25 studies (n = 2,502 SLE / 1,317 LN): for active vs
  inactive LN, **sensitivity 0.74**, **specificity 0.77** (AUC 0.84);
  for LN diagnosis vs non-LN SLE, sensitivity 0.58 / specificity 0.75
  (AUC 0.79). One of the strongest serological correlates of LN
  activity.
  https://pubmed.ncbi.nlm.nih.gov/22777943/

- **von Stuckrad et al., 2020 — "SIGLEC1 (CD169) is a sensitive biomarker
  for the deterioration of the clinical course in childhood SLE"**,
  *Lupus*. Monocyte CD169 (Siglec-1) by flow cytometry is an IFN-α
  surrogate that responds same-day to disease-activity changes;
  validated against SLEDAI in pediatric SLE. Mechanistically the most
  direct readout of type-I IFN activity short of mRNA assays — but
  requires whole-blood flow cytometry, which is hard to miniaturise.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7684796/

- **Enocsson et al., 2021 — "C-Reactive Protein Levels in SLE Are
  Modulated by the Interferon Gene Signature and CRP Gene
  Polymorphism rs1205"**, *Frontiers in Immunology*. Documents the
  blunted-CRP-in-flare phenomenon: type-I IFN suppresses hepatic CRP
  production, so CRP fails to track SLE activity in the way it does
  in bacterial infection. Direct evidence for *not* relying on CRP
  alone as a home-monitor analyte.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7876312/

- **Soliman & Mohan, 2017 — "Lupus nephritis biomarkers"**,
  *Clinical Immunology* (PMID 27498110); **Brunner et al., 2012 —
  "Association of noninvasively measured renal protein biomarkers
  with histologic features of lupus nephritis"**, *Arthritis &
  Rheumatism* 64(8):2687–2697 (PMID 22328173, PMC3381849); and
  **Smith et al., 2016 — "International validation of a urinary
  biomarker panel for identification of active lupus nephritis in
  children"**, *Pediatric Nephrology* (PMC5203828, senior author
  Brunner). Two distinct urinary panels in the lupus-nephritis
  literature: (a) Brunner 2012, n = 76 with kidney biopsy, panel
  spans MCP-1, NGAL, ALCAM, KIM-1, VCAM-1, ceruloplasmin,
  α1-acid-glycoprotein, transferrin, lipocalin-like prostaglandin-D
  synthase — NGAL + creatinine-clearance + MCP-1 reaches **AUC 0.83**
  for chronicity; (b) Smith 2016, the *combined* panel (AGP +
  ceruloplasmin + LPGDS + transferrin) reaches **AUC 0.949** for
  active LN in two international JSLE cohorts (n = 91). ALCAM is the
  most-developed-as-a-device single member of the family
  (Stanley 2022, see §1c). Earlier drafts of this LANDSCAPE
  conflated these two papers under a single "Brunner 2016" citation
  pointing to PMC5203828 — corrected during Phase 1 audit.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC3381849/ ·
  https://pmc.ncbi.nlm.nih.gov/articles/PMC5203828/

### 1c. Device / digital prior art for SLE

- **Jupe et al., 2023 — "Tracking SLE Longitudinally
  Using Biosensor and Patient-Reported Data: The OASIS Study"**,
  *BioTech*. Fully decentralized smartwatch + app study: 550
  participants completed digital surveys, 144 (26%) consented to a
  smartwatch, and 68 contributed medical records for
  adjudication-grade analysis. Those data feed a multi-feature
  classifier that separates flare-risk from non-risk. Closest
  published prior art for digitally tracked, home-based SLE monitoring
  — but the modality is heart-rate / activity / sleep, not biomarker.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC10660535/ · https://www.mdpi.com/2673-6284/12/4/62

- **Stanley et al., 2022 — "A novel technology for home monitoring
  of lupus nephritis that tracks the pathogenic urine biomarker
  ALCAM"**, *Frontiers in Immunology*. Smartphone-read lateral-flow
  assay for urine CD166/ALCAM. AUC 0.93 (active LN vs healthy), AUC
  0.86 (active LN vs SLE without active LN). Direct precedent for the
  device form factor; restricted to lupus nephritis.
  https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1044743/full
  · https://pmc.ncbi.nlm.nih.gov/articles/PMC9780296/

- **Wisniewski et al., 2017 — "Development and validation of an
  impedance biosensor for point-of-care detection of VCAM-1 toward
  lupus diagnostics"**, *Future Science OA*. POC impedance sensor for
  serum VCAM-1, 50 µL, ~15 min. Earlier proof-of-concept for
  electrochemical, single-marker SLE POC.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC5583674/

- **Tu et al., 2023 — "A wireless patch for the monitoring of
  C-reactive protein in sweat"**, *Nature Biomedical Engineering*.
  Caltech wearable that does iontophoretic sweat extraction and on-
  patch graphene-aptamer sensing of CRP, with demonstrated
  correlation against serum CRP in small pilot cohorts spanning COPD,
  active infection, and heart-failure subjects (single- to low-
  double-digit subjects per group — pilot validation, not powered
  clinical study). Most credible *wearable* (not finger-prick)
  inflammatory-marker patch in the literature; CRP itself responds
  weakly to SLE flare (see Enocsson 2021 above) but the platform is
  generic.
  https://www.nature.com/articles/s41551-023-01059-5 ·
  https://pmc.ncbi.nlm.nih.gov/articles/PMC10592261/

- **Anifrolumab (Saphnelo) and the IFN gene signature** —
  Vital et al., 2022, *Annals of the Rheumatic Diseases*. Phase III
  TULIP-1/2 stratified on a 4-gene type-I IFN signature; 82.6% of
  enrolled patients were IFNGS-high. Establishes that an IFN-pathway
  surrogate is therapeutically actionable — a key motivation for any
  home assay that can read out IFN activity (e.g., via Galectin-9,
  CXCL10, or Siglec-1).
  https://pmc.ncbi.nlm.nih.gov/articles/PMC9213795/

---

## 2. "Competitors" — existing implementations we'd be benchmarked against

The space splits into three tiers; a home-device project competes with
all three depending on framing.

### 2a. Lab-based commercial SLE biomarker panels (the analytical bar)

- **Exagen AVISE Lupus** — 10-marker venous blood test (CB-CAPs:
  EC4d, BC4d; autoantibodies including anti-dsDNA, anti-CENP, anti-
  Sm, etc.). Putterman et al. 2014 (*Clin Transl Sci*) reports
  approximately 80% sensitivity / 86% specificity for SLE vs other
  rheumatic disease at one cutpoint; Wallace et al. 2019 and other
  Exagen-sponsored validation work report different sens/spec pairs
  at different cutpoints, so the headline pair should always be cited
  with the originating study and threshold. Diagnosis-oriented, not
  flare-monitoring-oriented.
  https://exagen.com/tests/lupus/ ·
  https://pmc.ncbi.nlm.nih.gov/articles/PMC5101629/

- **Exagen AVISE SLE Monitor / SLE Prognostic** — proprietary
  longitudinal lupus disease-activity panel.
  https://exagen.com/tests/sle-monitoring/

- **Standard-of-care lab panel**: ESR, CRP, CBC (→ NLR/PLR/SII),
  C3, C4, anti-dsDNA, urinalysis ± urine protein:creatinine. This is
  the de facto "competitor" for routine activity monitoring; any home
  device must justify itself against the cost, latency, and venous-
  draw burden of this panel.

### 2b. Digital / wearable SLE-monitoring efforts

- **Progentec / LupusCorner OASIS** — decentralized smartwatch +
  app study; patent-encumbered "flare-risk" model based on activity,
  HRV, sleep, and PROs. Partnered with GSK for benlysta-related
  studies.
  https://oasis.lupuscorner.com/ ·
  https://www.fiercebiotech.com/medtech/glaxosmithkline-taps-progentec-to-study-effects-ai-tech-wearable-devices-lupus-treatment

- **Mymee digital therapeutic + tele-coaching** (Knippenberg et al.,
  2020, *J Med Internet Res*). 16-week RCT pilot of an
  app-plus-coach intervention reporting improved patient-reported
  fatigue, pain interference, and other QoL domains vs usual care.
  Behavior-based, *not* a biomarker monitor — included here because
  it is the most-cited consumer-grade SLE app and any home device
  will compete with it for patient time/attention. Mymee markets
  itself as a digital therapeutic / wellness coaching service rather
  than as an FDA-cleared device; FDA-database and web searches in
  this audit pass returned no 510(k) clearance for the SLE product,
  consistent with that positioning, though [UNVERIFIED: absence of a
  public 510(k) hit is not strict proof of absence — confirm with
  openFDA or Mymee directly before publication.]
  https://www.jmir.org/2020/10/e23868

- **LupusPRO and LIT (Lupus Impact Tracker)** — disease-specific
  patient-reported outcome instruments developed by Jolly and
  colleagues that are commonly embedded in remote-monitoring apps;
  relevant as the standard subjective layer any biomarker device
  would be paired with. Jolly et al. 2012, *Seminars in Arthritis &
  Rheumatism* 42(1):56–65 is the primary 44-item LupusPRO development
  and validation paper, reporting internal-consistency reliability
  0.68–0.94, test–retest 0.55–0.92, construct validity r > 0.50 vs
  SF-36, and criterion validity r > −0.35 vs disease activity.
  Companion LIT validation: Jolly et al. 2014, *Arthritis Care &
  Research* 66(10):1542–50.
  https://pubmed.ncbi.nlm.nih.gov/22480408/ ·
  https://pubmed.ncbi.nlm.nih.gov/24757021/

- **Progentec aiSLE DX Flare Risk Index** — 11-protein plasma panel
  (osteopontin/OPN, TNFRI, TNFRII, BLyS/BAFF, MCP-1, IFN-γ,
  MIG/CXCL9, IL-6, IL-10, IL-17A, CRP — cytokines, chemokines,
  soluble receptors selected for pre-flare alteration) reduced to a
  weighted score stratified into Low / Medium / High risk for flare
  in the next 12 weeks. Munroe et al. 2023, *Arthritis &
  Rheumatology* report **AUC 0.755** (95% CI 0.660–0.849, p < 0.0001)
  on n = 106 with 46 pre-flare and 53 pre-non-flare samples;
  **maximum sensitivity 97%** at the −6.4 cutoff (NPV 94%) and
  **maximum specificity 98%** at the +9.0 cutoff (PPV 88%) —
  importantly, these are operating points at *different* cutoffs of
  the FRI score, not a co-achieved (97%, 98%) pair, and the
  published odds ratio for a positive vs negative score is **≈ 5.0**.
  The score range in the primary text is **−6.4 to +9.0** (Phase 1
  audit correction; previous drafts of this LANDSCAPE quoted
  −30 to +30, and the panel composition differed from the published
  list — corrected here). Orderable through Mayo Clinic Laboratories.
  The published numbers are Progentec-led and retrospective on a
  single discovery cohort — they should be treated as the headline
  rather than independently replicated SOTA.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/ ·
  https://pubmed.ncbi.nlm.nih.gov/36245261/ ·
  https://www.progentec.com/aisle-dx-fri ·
  https://www.testcatalog.org/show/LFRI

### 2c. Single-biomarker / single-organ home-test prototypes

- **Mohan/Willson lab (U. Houston) ALCAM lateral-flow assay** with
  smartphone time-gated readout — closest direct precedent; lupus-
  nephritis only.
  https://mohanlab.bme.uh.edu/smartphone-based/

- **Caltech sweat-CRP wireless patch** (Tu et al. 2023) — generic
  wearable inflammation patch; not lupus-specific but the platform
  most likely to be adapted to other cytokines (IL-6, IFN-γ).

- **General-purpose POC immunoassay platforms** the project would
  have to choose between or beat: lateral-flow + smartphone imaging
  (Abingdon Health, LumiraDx-style), microfluidic ELISA chips,
  electrochemical aptamer biosensors, vertical-flow assays, surface-
  plasmon-resonance miniature readers. Reviewed in Sensors &
  Diagnostics 2024:
  https://pubs.rsc.org/en/content/articlehtml/2024/sd/d3sd00258f

---

## 3. Target benchmarks and current SOTA

The benchmarks below are what a successful home device + biomarker
panel would have to meet or exceed. Numbers are quoted from the cited
sources verbatim where available; rough or single-study figures are
flagged. ROADMAP success criteria for the disease-activity panel and
device milestones should bind to the §3a / §3b / §3c values here
(see ROADMAP.md).

### 3a. Disease-activity correlation (analyte vs SLEDAI / BILAG)

- Serum IP-10 (CXCL10) vs SLEDAI: pooled Spearman **r = 0.29** (95% CI
  0.22–0.35), n = 11 studies. Source: Lee et al. 2019 meta-analysis.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6801540/
- Urine IP-10 vs renal SLEDAI: pooled **r = 0.29** (95% CI 0.05–0.50).
  Same source.
- Interferon protein signature (IFNPS) vs SLEDAI: Spearman
  **r ≈ 0.45**; 21-gene IFN gene signature vs SLEDAI: **r ≈ 0.19**.
  Source: Rodero et al. 2020, *Scientific Reports*.
  [UNVERIFIED: these specific decimals were not re-confirmed against
  the paper's Figure 6 / supplementary tables in this audit pass —
  re-extract from primary text before binding ROADMAP success
  criteria to them.]
  https://www.nature.com/articles/s41598-020-60563-9
- Anti-dsDNA + C3/C4 progressive change for predicting flare in
  hypocomplementemic SACQ-SLE: combined progressive C3↓ +
  anti-dsDNA↑ → **specificity 97.8%**; combined progressive C4↓ *or*
  anti-dsDNA↑ → **sensitivity 71.0%**. Primary source: **Miyawaki
  et al., 2018**, *Lupus* (PMID 30309286), reviewed by Weinstein
  2023. Steiman 2010 (Toronto SACQ cohort) reports the *opposite*
  finding (no flare-prediction from anti-dsDNA / complement
  fluctuations); both must be cited side-by-side, not collapsed.
  https://pubmed.ncbi.nlm.nih.gov/30309286/
- SII vs SLEDAI: **AUC 0.930** at cutoff 681.3 (77% sens / 76% spec),
  with SII–SLEDAI Pearson r = 0.698. Source: **Akdogan & Melikoglu
  2024**, *N Clin Istanb* (PMC11095327; n = 68 SLE + 69 controls,
  case-control). Earlier drafts of this LANDSCAPE attributed
  PMC11095327 to "Liu et al. 2024" with NLR/SII AUC 0.96/0.963 —
  the actual paper at that PMC ID is Akdogan & Melikoglu and reports
  only the 0.930 figure (Phase 1 audit correction). The wider SII-
  in-SLE literature reports AUC ≈ 0.7–0.85 vs SLEDAI activity (e.g.
  AUC 0.708 in Zhang 2024 ref [76]), so the Akdogan 0.930 figure is
  a credible upper-end *single-cohort* baseline rather than meta-
  analytic SOTA. NLR-specific AUC against SELENA-SLEDAI severe flare
  is not separately reported in the Akdogan cohort.
- Anti-C1q (active vs inactive lupus nephritis): pooled **sensitivity
  0.74**, **specificity 0.77**, **AUC 0.84**. Source: Yin et al. 2012
  meta-analysis (n = 25 studies; 2,502 SLE / 1,317 LN).
  https://pubmed.ncbi.nlm.nih.gov/22777943/
- Baseline serum BLyS/BAFF ≥ 2 ng/mL as a flare predictor: pooled
  placebo arms of BLISS-52 / BLISS-76 (n = 562). Univariate analysis
  identified BLyS ≥ 2 ng/mL as a flare predictor across all three
  flare indices used (modified SLEDAI flare index, mSFI; SELENA-SLEDAI
  Flare Index, SFI; BILAG flare index, BFI); on multivariate analysis
  it remained independent on 2 of 3 indices at week 52. Source: Petri
  et al. 2013, *Arthritis & Rheumatism* 65(8):2143–53.
  https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/art.37995

### 3b. Diagnostic device benchmarks (closest device precedents)

- **Urine ALCAM lateral-flow + smartphone** (Stanley et al. 2022):
  - active LN vs healthy controls **AUC 0.93**
  - active LN vs SLE without active LN **AUC 0.86**
  Source: https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1044743/full
- **Exagen AVISE Lupus** (10-marker, lab):
  - diagnostic **sensitivity 80%**, **specificity 86%**.
  Source: https://exagen.com/tests/lupus/
- **Wisniewski et al. 2017 VCAM-1 impedance sensor**: ~50 µL urine,
  ~15 min runtime; reported as proof-of-concept rather than
  performance benchmark.
  Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC5583674/
- **OASIS digital model** (no biomarker): the medical-record-anchored
  classifier reports class-wise ROC of **0.74 (non-flare)** and
  **0.67 (flare)** under 10-fold cross-validation (5-fold: 0.69 / 0.56),
  with the self-reported-flare Bayesian sub-model scoring
  P(true-possible flare) > 0.85 (p < 0.001). Headline numbers are
  modest — the paper's own framing emphasises significance over
  discrimination.
  Source: https://www.mdpi.com/2673-6284/12/4/62

### 3c. Analytical sensitivity targets that a home assay must hit

The numbers below specify the dynamic range and precision a *home*
panel device would need to discriminate quiescent from flaring SLE.
ROADMAP success criteria for any wet-lab milestone should bind to
these.

- **CRP** (note: Enocsson 2021 above — type-I IFN suppresses CRP in
  SLE, so flare-CRP is muted relative to bacterial CRP). Healthy
  serum CRP is < ~3 mg/L; SLE flares rarely exceed ~10 mg/L. A home
  CRP assay therefore needs sub-mg/L resolution and a top-of-range
  reading at ≥ 20 mg/L to remain informative when CRP *does* spike.
  The Caltech sweat-CRP patch demonstrated correlation with serum
  CRP in pilot cohorts (small COPD/HF/infection groups, no SLE
  cohort).
- **IL-6**. Serum IL-6 in active SLE is typically tens of pg/mL.
  Practical home-target: limit-of-detection ≤ 5 pg/mL with
  inter-assay CV < 20% across 5–100 pg/mL. *Project-defined target
  (not literature-derived):* set so the assay can resolve quiescent
  vs flaring SLE given typical reported active-SLE serum IL-6
  concentrations; replace with a primary-source-anchored envelope
  before binding ROADMAP success criteria.
- **CXCL10 / IP-10**. Active-SLE serum CXCL10 is typically hundreds
  of pg/mL; commercial ELISA LoDs are 2–5 pg/mL. Home-target:
  LoD ≤ 50 pg/mL with linear range to ~2 ng/mL. *Project-defined
  target (not literature-derived):* no lateral-flow or wearable
  CXCL10 assay with published SLE-relevant LoD was located in this
  survey, so this envelope is set from the active-SLE concentration
  range, not from a precedent device.
- **Anti-dsDNA / C3 / C4**. The complement-based gold standard:
  C3 reference range ≈ 0.9–1.8 g/L, C4 ≈ 0.1–0.4 g/L. A home assay
  has to resolve a ~30% drop reliably, which usually means CV < 10%
  at the low end of normal. Anti-dsDNA is intrinsically a moving
  target across assay platforms — chemiluminescent immunoassay (CIA)
  and ELISA show only moderate agreement (Cronbach's α ≈ 0.57) on
  paired samples (Diagnostics 2021, 11(11):1940,
  https://www.mdpi.com/2075-4418/11/11/1940), so a home-format must
  be benchmarked against a single reference platform.

### 3d. Clinical end-points the device must align with

- **SLEDAI-2K**: 24 weighted clinical/lab variables over 30 days;
  range 0–105. Validated against BILAG and sensitive to change.
  Primary source: Gladman, Ibañez, Urowitz, *J Rheumatol* 2002;
  29(2):288–91 (PMID 11838846). Online calculator (secondary):
  https://www.mdcalc.com/calc/10099/systemic-lupus-erythematosus-disease-activity-index-2000-sledai-2k
  https://www.jrheum.org/content/29/2/288 ·
  https://pubmed.ncbi.nlm.nih.gov/11838846/
- **BILAG-2004**: organ-system letter scores; validated, more
  granular than SLEDAI; used for the SRI composite.
  https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/acr.24221
- **DORIS remission** and **LLDAS**: treat-to-target endpoints in
  the EULAR 2023 update; any home-monitoring claim should articulate
  whether it predicts loss-of-LLDAS or impending flare.

---

## 4. Data sources

### 4a. Public clinical / cohort datasets

- **Hopkins Lupus Cohort** — 2,000+ longitudinal SLE patients with
  serial SLEDAI, complement, anti-dsDNA, medication exposure.
  Restricted access via collaboration. https://www.hopkinslupus.org/
- **SLICC (Systemic Lupus International Collaborating Clinics)
  Inception Cohort** — multi-center longitudinal cohort; data shared
  by application. https://www.slicc.org/
- **LUMINA** ("LUpus in MInorities: NAture vs Nurture") — multi-
  ethnic longitudinal SLE cohort established 1994 as a UAB / UTHSC-
  Houston / U. Puerto Rico collaboration (PIs include G. S. Alarcón
  and J. D. Reveille). Hispanic, African-American, Caucasian
  participants meeting ≥4 ACR criteria with ≤5 years disease
  duration. No public download portal — access is via direct PI
  collaboration with UAB / UTHSC.
- **PROFILE** — separate U.S. multi-ethnic SLE genetics/outcomes
  cohort, multi-institution: UAB, Johns Hopkins, Northwestern, U.
  Texas-Houston, U. Puerto Rico (PIs include Alarcón, McGwin, Petri,
  Reveille, Ramsey-Goldman, Kimberly; supported by NIAMS P01AR49084).
  Eligibility: ≥16 y/o, SLE duration ≤10 y, Hispanic / African-
  American / Caucasian. Baseline characteristics: Alarcón et al.,
  *Lupus* 2002. No public download portal — access is via direct PI
  collaboration with the participating institutions.
  https://pubmed.ncbi.nlm.nih.gov/11958584/
- **dbGaP / NIH AMP-AI/AMP-RA SLE programs** — SLE multi-omics
  datasets, controlled-access via dbGaP. https://www.ncbi.nlm.nih.gov/gap/
- **GEO / ArrayExpress IFN-signature transcriptomic studies** — many
  SLE PBMC microarray and RNA-seq series are public (e.g., GSE39088,
  GSE49454). Useful for in silico panel development before any wet
  work.
- **OASIS study data** (Progentec / LupusCorner) — proprietary, not
  expected to be redistributable.

### 4b. Datasets useful for analyte-level modeling

- **NHANES** — population reference distributions for CRP, ANA,
  CBC. https://www.cdc.gov/nchs/nhanes/ — free.
- **UK Biobank** — large-scale serum proteomics (Olink Explore 3072)
  including CXCL10, IL-6, BAFF; SLE phenotypes are sparse but
  inflammation markers are dense. Application required, fee-based.
  https://www.ukbiobank.ac.uk/

### 4c. Standards / regulatory references

- **FDA Biomarker Qualification Program** — for any panel intended
  as a regulatory-recognized SLE-activity biomarker.
  https://www.fda.gov/drugs/drug-development-tool-ddt-qualification-programs/biomarker-qualification-program
- **EULAR 2023 SLE management recommendations** — frame the clinical
  decisions a home device would inform.
  https://ard.eular.org/article/S0003-4967(24)00386-8/fulltext

### 4d. Licensing notes

- Hopkins, SLICC, PROFILE, LUMINA, AMP, UK Biobank: **license-
  restricted, application-gated**. Plan for collaborator-mediated
  access, not download.
- GEO / ArrayExpress / dbGaP open-access subsets: **open** (some
  controlled). Sufficient for in silico marker triage.
- Exagen AVISE results, Progentec OASIS data: **proprietary**,
  unlikely to be available for re-analysis.
- The candidate's stated goal #1 (curating a literature-grounded
  ranked list of markers) is achievable purely from open literature
  and public transcriptomics. Goal #2 (ranking device approaches)
  needs no patient-level data at all in its first pass — this is
  important for scoping.

---

## 5. References

```references
[
  {
    "title": "Biomarkers for systemic lupus erythematosus: A scoping review",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11450456/",
    "authors": "Zhang et al.",
    "year": 2024,
    "venue": "Immunity, Inflammation and Disease"
  },
  {
    "title": "Measures of Adult Systemic Lupus Erythematosus: Disease Activity and Damage",
    "url": "https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/acr.24221",
    "authors": "Arora et al.",
    "year": 2020,
    "venue": "Arthritis Care & Research"
  },
  {
    "title": "EULAR recommendations for the management of systemic lupus erythematosus: 2023 update",
    "url": "https://ard.eular.org/article/S0003-4967(24)00386-8/fulltext",
    "authors": "Fanouriakis et al.",
    "year": 2024,
    "venue": "Annals of the Rheumatic Diseases"
  },
  {
    "title": "The baseline interferon signature predicts disease severity over the subsequent 5 years in systemic lupus erythematosus",
    "url": "https://link.springer.com/article/10.1186/s13075-021-02414-0",
    "authors": "Rose et al.",
    "year": 2021,
    "venue": "Arthritis Research & Therapy"
  },
  {
    "title": "Interferon-Inducible Protein 10 and Disease Activity in Systemic Lupus Erythematosus and Lupus Nephritis: A Systematic Review and Meta-Analysis",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6801540/",
    "authors": "Lee et al.",
    "year": 2019,
    "venue": "Cells"
  },
  {
    "title": "Galectin-9 is an easy to measure biomarker for the interferon signature in systemic lupus erythematosus and antiphospholipid syndrome",
    "url": "https://pubmed.ncbi.nlm.nih.gov/30185417/",
    "authors": "van den Hoogen et al.",
    "year": 2018,
    "venue": "Annals of the Rheumatic Diseases"
  },
  {
    "title": "Complement as a Biomarker for Systemic Lupus Erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9953581/",
    "authors": "Weinstein et al.",
    "year": 2023,
    "venue": "Biomedicines"
  },
  {
    "title": "A potential biomarker of disease activity in systemic lupus erythematosus, systemic immune-inflammation index",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11095327/",
    "authors": "Akdogan and Melikoglu",
    "year": 2024,
    "venue": "Northern Clinics of Istanbul"
  },
  {
    "title": "Tracking of Systemic Lupus Erythematosus (SLE) Longitudinally Using Biosensor and Patient-Reported Data: A Report on the Fully Decentralized Mobile Study to Measure and Predict Lupus Disease Activity Using Digital Signals—The OASIS Study",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10660535/",
    "authors": "Jupe et al.",
    "year": 2023,
    "venue": "BioTech"
  },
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
    "title": "Anifrolumab efficacy and safety by type I interferon gene signature and clinical subgroups in patients with SLE: post hoc analysis of pooled data from two phase III trials",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9213795/",
    "authors": "Vital et al.",
    "year": 2022,
    "venue": "Annals of the Rheumatic Diseases"
  },
  {
    "title": "Using the circulating proteome to assess type I interferon activity in systemic lupus erythematosus",
    "url": "https://www.nature.com/articles/s41598-020-60563-9",
    "authors": "Rodero et al.",
    "year": 2020,
    "venue": "Scientific Reports"
  },
  {
    "title": "The Avise Lupus Test and Cell-bound Complement Activation Products Aid the Diagnosis of Systemic Lupus Erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5101629/",
    "authors": "Putterman et al.",
    "year": 2014,
    "venue": "Clinical and Translational Science"
  },
  {
    "title": "Systemic lupus erythematosus disease activity index 2000",
    "url": "https://pubmed.ncbi.nlm.nih.gov/11838846/",
    "authors": "Gladman, Iba\u00f1ez, Urowitz",
    "year": 2002,
    "venue": "Journal of Rheumatology"
  },
  {
    "title": "Prolonged Serologically Active Clinically Quiescent Systemic Lupus Erythematosus: Frequency and Outcome",
    "url": "https://pubmed.ncbi.nlm.nih.gov/20595281/",
    "authors": "Steiman, Gladman, Iba\u00f1ez, Urowitz",
    "year": 2010,
    "venue": "Journal of Rheumatology"
  },
  {
    "title": "Diagnostic value of serum anti-C1q antibodies in patients with lupus nephritis: a meta-analysis",
    "url": "https://pubmed.ncbi.nlm.nih.gov/22777943/",
    "authors": "Yin et al.",
    "year": 2012,
    "venue": "Lupus"
  },
  {
    "title": "SIGLEC1 (CD169) is a sensitive biomarker for the deterioration of the clinical course in childhood systemic lupus erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7684796/",
    "authors": "von Stuckrad et al.",
    "year": 2020,
    "venue": "Lupus"
  },
  {
    "title": "C-Reactive Protein Levels in Systemic Lupus Erythematosus Are Modulated by the Interferon Gene Signature and CRP Gene Polymorphism rs1205",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7876312/",
    "authors": "Enocsson et al.",
    "year": 2021,
    "venue": "Frontiers in Immunology"
  },
  {
    "title": "International validation of a urinary biomarker panel for identification of active lupus nephritis in children",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5203828/",
    "authors": "Smith et al. (senior author Brunner)",
    "year": 2016,
    "venue": "Pediatric Nephrology"
  },
  {
    "title": "Association of noninvasively measured renal protein biomarkers with histologic features of lupus nephritis",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC3381849/",
    "authors": "Brunner et al.",
    "year": 2012,
    "venue": "Arthritis & Rheumatism"
  },
  {
    "title": "Progressive reduction of serum complement levels: a risk factor for relapse in patients with hypocomplementemia in systemic lupus erythematosus",
    "url": "https://pubmed.ncbi.nlm.nih.gov/30309286/",
    "authors": "Miyawaki et al.",
    "year": 2018,
    "venue": "Lupus"
  },
  {
    "title": "Targeting BAFF and APRIL in systemic lupus erythematosus and other antibody-associated diseases",
    "url": "https://www.tandfonline.com/doi/full/10.1080/08830185.2016.1276903",
    "authors": "Samy et al.",
    "year": 2017,
    "venue": "International Reviews of Immunology"
  },
  {
    "title": "Inverse association between circulating APRIL levels and serological and clinical disease activity in patients with systemic lupus erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC1755113/",
    "authors": "Stohl et al.",
    "year": 2004,
    "venue": "Annals of the Rheumatic Diseases"
  },
  {
    "title": "Disease-specific patient reported outcome tools for systemic lupus erythematosus",
    "url": "https://pubmed.ncbi.nlm.nih.gov/22480408/",
    "authors": "Jolly et al.",
    "year": 2012,
    "venue": "Seminars in Arthritis and Rheumatism"
  },
  {
    "title": "Baseline characteristics of a multiethnic lupus cohort: PROFILE",
    "url": "https://pubmed.ncbi.nlm.nih.gov/11958584/",
    "authors": "Alarc\u00f3n et al.",
    "year": 2002,
    "venue": "Lupus"
  },
  {
    "title": "Comparisons of Anti-dsDNA Antibody Detection Methods by Chemiluminescent Immunoassay and Enzyme-Linked Immunosorbent Assay in Systemic Lupus Erythematosus",
    "url": "https://www.mdpi.com/2075-4418/11/11/1940",
    "authors": "Bizzaro et al.",
    "year": 2021,
    "venue": "Diagnostics (MDPI)"
  },
  {
    "title": "Baseline Predictors of Systemic Lupus Erythematosus Flares: Data From the Combined Placebo Groups in the Phase III Belimumab Trials",
    "url": "https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/art.37995",
    "authors": "Petri et al.",
    "year": 2013,
    "venue": "Arthritis & Rheumatism"
  },
  {
    "title": "Development and validation of the Lupus Impact Tracker: a patient-completed tool for clinical practice to assess and monitor the impact of systemic lupus erythematosus",
    "url": "https://pubmed.ncbi.nlm.nih.gov/24757021/",
    "authors": "Jolly et al.",
    "year": 2014,
    "venue": "Arthritis Care & Research"
  },
  {
    "title": "A Flare Risk Index Informed by Select Immune Mediators in Systemic Lupus Erythematosus",
    "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10106527/",
    "authors": "Munroe et al.",
    "year": 2023,
    "venue": "Arthritis & Rheumatology"
  },
  {
    "title": "Health-Related Quality of Life Improvements in Systemic Lupus Erythematosus Derived from a Digital Therapeutic Plus Tele-Health Coaching Intervention: Randomized Controlled Pilot Trial",
    "url": "https://www.jmir.org/2020/10/e23868",
    "authors": "Knippenberg et al.",
    "year": 2020,
    "venue": "Journal of Medical Internet Research"
  },
  {
    "title": "Portable microfluidic immunoassay platform for the detection of inflammatory protein biomarkers",
    "url": "https://pubs.rsc.org/en/content/articlehtml/2024/sd/d3sd00258f",
    "authors": "Bhuiyan et al.",
    "year": 2024,
    "venue": "Sensors & Diagnostics (RSC)"
  },
  {
    "title": "Lupus nephritis biomarkers",
    "url": "https://pubmed.ncbi.nlm.nih.gov/27498110/",
    "authors": "Soliman and Mohan",
    "year": 2017,
    "venue": "Clinical Immunology"
  },
  {
    "title": "Randomised prospective trial to assess the clinical utility of multianalyte assay panel with complement activation products for the diagnosis of SLE",
    "url": "https://pubmed.ncbi.nlm.nih.gov/31592328/",
    "authors": "Wallace et al.",
    "year": 2019,
    "venue": "Lupus Science & Medicine"
  }
]
```
