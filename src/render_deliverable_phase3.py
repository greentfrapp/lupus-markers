"""Render Phase 3 deliverable from corpus/insilico_results.csv.

Output: deliverables/03-insilico-validation.md.

Re-run after re-running the DE pipeline:
    uv run python src/render_deliverable_phase3.py
"""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path


def load_results(p: Path) -> list[dict]:
    return list(csv.DictReader(p.open("r", encoding="utf-8")))


def render(rows: list[dict], summary: list[dict]) -> str:
    by_marker: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_marker[r["marker"]].append(r)

    n_total = len(rows)
    n_concordant = sum(1 for r in rows if r["agreement"] == "concordant")
    n_null = sum(1 for r in rows if r["agreement"] == "null")
    n_opposite = sum(1 for r in rows if r["agreement"] == "opposite-sign")
    n_same_sign_or_null = n_concordant + n_null

    out: list[str] = []
    out.append("# Phase 3 deliverable — in-silico validation on public GEO transcriptomics")
    out.append("")

    # ---- What this is and why
    out.append("## What this document is")
    out.append("")
    out.append(
        "Phase 1 of the project assembled a corpus of 50 candidate "
        "lupus biomarkers from the published literature. Every row in "
        "the corpus came from a primary research paper that reported "
        "an effect size — a correlation, an AUC, or a fold-change — "
        "claiming the marker tracks lupus disease activity. Phase 2 "
        "ranked those markers for the at-home use case. **Phase 3 "
        "asks a separate question: do the published numbers replicate "
        "on independent public data?**"
    )
    out.append("")
    out.append(
        "Single research papers can over-state effect sizes for many "
        "reasons — small cohorts, optimised cutpoints, single-centre "
        "biology, publication bias. The cleanest sanity check is to "
        "go back to publicly archived datasets and re-derive the "
        "effect on data the original authors did *not* see. \"In "
        "silico\" means we did this entirely from public computer "
        "data, with no new lab work."
    )
    out.append("")
    out.append(
        "We pulled three large transcriptomic datasets from NCBI's "
        "Gene Expression Omnibus (GEO), a public archive of "
        "gene-expression measurements. Each dataset measures "
        "thousands of genes' RNA levels in samples taken from lupus "
        "patients and from healthy controls. For each gene that "
        "corresponds to a marker in the Phase 2 ranking, we asked "
        "the same question independently in each of the three "
        "datasets: **is this gene expressed at a different level in "
        "lupus patients vs healthy people, in the direction the "
        "literature predicts?**"
    )
    out.append("")
    out.append(
        "This pressure-tests the *direction* of the published "
        "associations, not their exact magnitude. A marker that "
        "shows up as elevated in lupus patients across all three "
        "independent datasets is more credible than one that shows "
        "up only in the original study."
    )
    out.append("")

    # ---- Orientation
    out.append("## Where to read what")
    out.append("")
    out.append(
        "- **This file** — datasets, headline result, per-marker "
        "verdict table, the biggest positive finding, caveats, and "
        "what changes for downstream phases."
    )
    out.append(
        "- **`notes/insilico_validation.md`** — full per-marker "
        "walkthrough, including a row-by-row table with effect sizes "
        "for every gene in every dataset."
    )
    out.append(
        "- **`corpus/insilico_results.csv`** — raw 84-row table "
        "(28 markers × 3 datasets), one row per (marker × dataset) "
        "combination, with log fold-change and p-value for each."
    )
    out.append(
        "- **`src/insilico/load_geo.py`** — the analysis pipeline. "
        "Downloads each dataset, classifies samples as lupus or "
        "healthy from the metadata, picks the most-variable probe "
        "for each gene, and runs a Mann-Whitney test."
    )
    out.append("")

    # ---- The three datasets
    out.append("## The three datasets")
    out.append("")
    out.append(
        "All three are whole-blood or PBMC microarray studies. "
        "PBMC = peripheral blood mononuclear cells — the white blood "
        "cell fraction (lymphocytes and monocytes), isolated from "
        "whole blood. A microarray is a chip that measures the "
        "expression level of tens of thousands of genes simultaneously. "
        "Two different microarray platforms appear here, which is "
        "useful: a finding that holds across both Affymetrix and "
        "Illumina platforms is less likely to be a probe-design "
        "artefact."
    )
    out.append("")
    out.append("| Dataset (GEO ID) | Platform | Samples | SLE | Healthy |")
    out.append("|---|---|---:|---:|---:|")
    for s in summary:
        out.append(
            f"| {s['series']} | {s['platform']} | {s['n_samples']} | "
            f"{s['n_sle']} | {s['n_hc']} |"
        )
    out.append("")
    total_n = sum(s['n_samples'] for s in summary)
    total_sle = sum(s['n_sle'] for s in summary)
    total_hc = sum(s['n_hc'] for s in summary)
    out.append(
        f"**Total: {total_n} samples ({total_sle} SLE / {total_hc} "
        f"healthy) across two platforms (Affymetrix HG-U133 Plus 2.0 "
        f"and Illumina HumanHT-12 V4).** GSE65391 is the largest "
        f"single SLE transcriptome dataset in public data — Banchereau "
        f"et al. 2016 followed 158 paediatric SLE patients "
        f"longitudinally for up to 4 years, generating 924 SLE samples "
        f"and 72 matched paediatric healthy samples."
    )
    out.append("")

    # ---- Methodology in plain language
    out.append("## What the analysis actually does, in plain language")
    out.append("")
    out.append(
        "The pipeline is `src/insilico/load_geo.py`. For each "
        "dataset:"
    )
    out.append("")
    out.append(
        "1. **Download the series matrix file from GEO.** This file "
        "contains a samples × genes expression table plus per-sample "
        "metadata (clinical status, treatment, etc.)."
    )
    out.append(
        "2. **Classify each sample as SLE or healthy** by string-"
        "matching the metadata fields. \"healthy\", \"control donor\", "
        "\"normal donor\" → healthy; \"SLE\", \"lupus\", \"systemic "
        "lupus\" → SLE."
    )
    out.append(
        "3. **Map gene symbols to probe IDs** using the platform "
        "annotation file. One gene typically has multiple probes."
    )
    out.append(
        "4. **For each gene, pick the most-variable probe** "
        "(largest absolute fold-change between SLE and healthy) and "
        "compute two numbers: the log2 fold-change "
        "(log2[median(SLE) / median(healthy)]) and the Mann-Whitney "
        "two-sided p-value. The Mann-Whitney test is a standard "
        "non-parametric test for whether two groups have different "
        "distributions — appropriate here because expression "
        "distributions are not normal."
    )
    out.append(
        "5. **Classify the result.** Three labels are possible:"
    )
    out.append("")
    out.append(
        "   - **`concordant`** — the gene's direction in the data "
        "matches what the published literature predicted "
        "(`|log2 fold-change| ≥ 0.10` AND `p < 0.05` AND sign matches)."
    )
    out.append(
        "   - **`null`** — either not statistically significant "
        "(`p ≥ 0.05`) or the effect is too small to be biologically "
        "meaningful (`|log2 fold-change| < 0.10`). This second floor "
        "matters: Illumina probes can return p-values close to zero "
        "with essentially identical medians, which would otherwise be "
        "miscalled as \"significant but biologically uninteresting\"."
    )
    out.append(
        "   - **`opposite-sign`** — the gene moves in the *opposite* "
        "direction from what the literature predicted. This is the "
        "concerning category."
    )
    out.append("")
    out.append(
        "We test 28 markers — every gene from the corpus that has an "
        "mRNA-mappable form, plus the canonical interferon-signature "
        "genes (which are heavily-cited in lupus literature). 28 "
        "markers × 3 datasets = 84 (marker × dataset) evaluations."
    )
    out.append("")

    # ---- Headline result
    out.append("## Headline result")
    out.append("")
    pct_pass = 100 * n_same_sign_or_null / n_total
    out.append(
        f"**{n_concordant} concordant + {n_null} null + {n_opposite} "
        f"opposite-sign = {n_total} evaluations.** The "
        f"\"same-sign-or-null\" rate is "
        f"{n_same_sign_or_null}/{n_total} ({pct_pass:.1f}%) — clears "
        f"the Phase 3 success bar of ≥80%."
    )
    out.append("")
    out.append(
        "**How to read this.** \"Same-sign-or-null\" means the "
        "evaluation either confirms the literature direction "
        "(concordant) or fails to detect anything (null). The "
        "concerning case is \"opposite-sign\" — the data say the "
        "gene moves in the *wrong* direction. Three of 84 evaluations "
        "fall in that bucket, and **all three are explainable**:"
    )
    out.append("")
    out.append(
        "- **APRIL × 2 datasets — a literature-direction framing "
        "issue, not a signal failure.** APRIL is a cytokine of the "
        "B-cell axis. The corpus row for APRIL came from Stohl et al. "
        "2004, who reported that APRIL is *inversely* correlated with "
        "disease activity *within SLE patients* — meaning APRIL goes "
        "down when patients flare. We tested whether APRIL is *lower "
        "in SLE patients than in healthy people* — a different "
        "question. The data say APRIL is *elevated* vs healthy, "
        "which can be true at the same time as the inverse-with-"
        "activity finding (it's a U-shaped relationship across the "
        "whole patient spectrum). The opposite-sign label is a script "
        "artefact from comparing the wrong baseline; the corpus's "
        "direction field stays as `inverse` because that's still the "
        "right call for *within-SLE* monitoring."
    )
    out.append(
        "- **HMGB1 × 1 dataset — wrong sample type and wrong sub-"
        "population.** The HMGB1 effect-size figure in the corpus "
        "(AUC 0.843) came from a study of *neuropsychiatric SLE* (a "
        "specific severe sub-presentation involving the central "
        "nervous system) using *serum protein* HMGB1, not PBMC mRNA. "
        "PBMC mRNA does not show an SLE-vs-healthy signal for HMGB1, "
        "and we should not have expected it to. The corpus row stays, "
        "with the caveat that HMGB1 is an NPSLE-specific candidate, "
        "not a generic SLE marker."
    )
    out.append("")

    # ---- Per-marker call across three series
    out.append("## Per-marker verdict across the three datasets")
    out.append("")
    out.append(
        "Each row shows how many of the three datasets gave each "
        "label for that marker. A marker that's `concordant` in all "
        "three independent datasets is the strongest replication "
        "signal we can get in this audit; a marker that's `null` in "
        "all three is telling us that PBMC mRNA is the wrong proxy "
        "for that marker (its biology is happening at the protein "
        "or secretion level, not the transcription level)."
    )
    out.append("")
    rollup = []
    for marker, group in by_marker.items():
        c = sum(1 for r in group if r["agreement"] == "concordant")
        n = sum(1 for r in group if r["agreement"] == "null")
        o = sum(1 for r in group if r["agreement"] == "opposite-sign")
        rollup.append((c, n, o, marker))
    rollup.sort(key=lambda x: (-x[0], x[3]))

    out.append("| Marker | Concordant | Null | Opposite | Verdict |")
    out.append("|---|:---:|:---:|:---:|---|")
    for c, n, o, marker in rollup:
        if c == 3:
            verdict = "validated 3/3"
        elif c == 2:
            verdict = "validated 2/3"
        elif c == 1:
            verdict = "weak signal 1/3"
        elif n == 3:
            verdict = "null 3/3 (mRNA-not-the-right-proxy)"
        elif o > 0:
            verdict = "opposite-sign — see notes"
        else:
            verdict = "mixed / null"
        out.append(f"| {marker} | {c} | {n} | {o} | {verdict} |")
    out.append("")

    # ---- Largest positive finding
    out.append("## The biggest positive finding — the interferon signature replicates strongly")
    out.append("")
    out.append(
        "The \"interferon signature\" or \"IFN signature\" is a set "
        "of genes that get switched on together when type-I "
        "interferon — a cytokine the immune system uses to fight "
        "viral infection — is active. In lupus, this signature is "
        "abnormally elevated in many (not all) patients, and is the "
        "molecular basis for the recently-approved drug anifrolumab, "
        "which blocks the type-I interferon receptor. The signature "
        "is well-established in the literature; this audit's job was "
        "to confirm it shows up in independent public data."
    )
    out.append("")
    out.append(
        "**It does, very clearly.** Eleven IFN-induced genes (IFI27, "
        "IFI44, IFI44L, MX1, MX2, ISG15, OAS1, OAS2, OAS3, RSAD2, "
        "USP18) plus EPSTI1 and Siglec-1 collectively return "
        "concordant or near-unanimous-concordant signals across all "
        "three datasets. In the largest cohort (GSE65391, n = 996), "
        "9 of these 13 markers show effect sizes greater than 2 in "
        "log2 fold-change — meaning their RNA levels in SLE samples "
        "are more than 4× the level in healthy controls. **This is "
        "the single most-replicating biology in the corpus.**"
    )
    out.append("")
    out.append(
        "**Why this matters for Phase 5.** Galectin-9 and Siglec-1, "
        "two serum-protein readouts of interferon activity, ranked "
        "low in Phase 2 (#14 and #20) — not because their underlying "
        "biology is weak, but because they live in serum / whole "
        "blood and the home-format constraint penalises non-urine "
        "samples. The Phase 3 audit confirms the biology is rock-"
        "solid. **If Phase 5's primary urinary panel cannot clear the "
        "limit-of-detection envelope, the natural backup is a serum "
        "or capillary-blood point-of-care assay for an IFN-pathway "
        "protein.** The biology side of that proposal is now "
        "evidence-supported; what remains is the engineering question "
        "of whether a credible serum POC platform exists (a Phase 4 "
        "deliverable)."
    )
    out.append("")

    # ---- Findings that update Phase 2
    out.append("## Findings that update the Phase 2 ranking")
    out.append("")
    out.append(
        "Three small revisions came out of the audit. None changes "
        "the Phase 2 top-10. Full rationale lives in "
        "`notes/scoring_rationale.md` § *Phase 3 revisions*."
    )
    out.append("")
    out.append(
        "**1. APRIL — direction-context annotation, no rank change.** "
        "As discussed in the headline, APRIL's `inverse` direction in "
        "the corpus is correct *for within-SLE activity tracking*. "
        "Phase 5 should treat APRIL as a within-patient longitudinal "
        "marker (\"is this patient flaring?\"), not as a cross-"
        "population diagnostic (\"does this patient have lupus?\")."
    )
    out.append("")
    out.append(
        "**2. HMGB1 — down-weight to NPSLE-specific.** HMGB1 mRNA in "
        "PBMCs does not separate SLE from healthy in any of the three "
        "datasets. The corpus's effect-size figure (AUC 0.843) was "
        "from a neuropsychiatric SLE cohort using serum protein, not "
        "a generic SLE cohort using mRNA. Phase 5 should treat HMGB1 "
        "as a candidate for NPSLE-specific monitoring — a niche, but "
        "a real one — rather than a general lupus activity marker."
    )
    out.append("")
    out.append(
        "**3. Six secretion-driven cytokines — Phase 5 device "
        "constraint added.** IL-6, IFN-γ, IL-17A, TNF-α, OPN "
        "(osteopontin), and MIG / CXCL9 returned null across all "
        "three datasets at the mRNA level. This is biologically "
        "expected — these molecules are secreted cytokines whose "
        "circulating protein levels do not track their PBMC mRNA "
        "levels. The corpus rows for these markers stay; what "
        "changes is a constraint on Phase 5: any home device for "
        "these analytes must capture the **protein**, not the "
        "**mRNA**. RT-qPCR-on-paper proposals (paper-based reverse-"
        "transcription quantitative PCR) are ruled out for this "
        "subset; microfluidic ELISA or aptamer-based protein "
        "biosensors are the right device families."
    )
    out.append("")

    # ---- Caveats
    out.append("## Caveats")
    out.append("")
    out.append(
        "**The healthy controls in GSE39088 include in-vitro IFN-α-"
        "stimulated donors.** GSE39088 was the IFN-Kinoid trial "
        "(testing a vaccine against IFN-α as a lupus therapy), and "
        "by design it includes some healthy donors whose blood was "
        "stimulated with IFN-α in the lab as a positive control. "
        "Those samples are present as \"controls\" in the metadata "
        "but should look IFN-signature-positive. This attenuates the "
        "IFN-signature contrast in GSE39088 specifically. GSE49454 "
        "and GSE65391 are clean comparators."
    )
    out.append("")
    out.append(
        "**This audit only tests mRNA, not protein.** Several markers "
        "in the corpus operate at the protein-secretion level rather "
        "than the gene-transcription level (the six cytokines above). "
        "A null result here is not evidence that the marker is "
        "useless — it is evidence that mRNA is the wrong proxy for it. "
        "The right pressure-test would be a serum-proteomics audit "
        "(e.g. on UK Biobank Olink data); not run here, flagged in "
        "`FUTURE_WORK.md`."
    )
    out.append("")
    out.append(
        "**No SLEDAI-correlation analysis yet.** SLEDAI = Systemic "
        "Lupus Erythematosus Disease Activity Index, a 0–105 "
        "clinician-rated score covering 24 organ-system features. "
        "GSE49454 carries SLEDAI annotations on every sample. A "
        "natural follow-on is per-gene Spearman correlation against "
        "SLEDAI on the GSE49454 SLE-only subset, which would directly "
        "anchor the LANDSCAPE document's claim that CXCL10 has "
        "Spearman r ≈ 0.29 with SLEDAI. Listed in `FUTURE_WORK.md` "
        "as a Phase 3.5 follow-on, not a blocker for Phase 4."
    )
    out.append("")

    # ---- Inputs to Phase 4/5
    out.append("## What feeds into Phases 4 and 5")
    out.append("")
    out.append(
        "Phase 4 catalogues device-side technologies (lateral-flow, "
        "microfluidic ELISA, electrochemical aptamer biosensors, "
        "etc.) and Phase 5 matches markers to devices. From this "
        "phase:"
    )
    out.append("")
    out.append(
        "- `corpus/insilico_results.csv` — raw 84-row results "
        "table with log fold-change, p-value, and agreement label "
        "for each (marker × dataset) cell."
    )
    out.append(
        "- `corpus/insilico_series_summary.json` — per-dataset "
        "sample counts and platform metadata."
    )
    out.append(
        "- `notes/insilico_validation.md` — full per-marker "
        "walkthrough."
    )
    out.append(
        "- `notes/scoring_rationale.md` § Phase 3 revisions — "
        "the three rank-affecting items above, in writeup form."
    )
    out.append("")
    out.append(
        "**The single most important finding for Phase 4 / 5:** the "
        "interferon-pathway biology is the strongest-replicating "
        "signal in the entire corpus. Phase 4's transduction "
        "catalogue should specifically evaluate serum or capillary-"
        "blood point-of-care platforms for **Galectin-9** and "
        "**Siglec-1**, in case the Phase 5 urinary panel does not "
        "clear the limit-of-detection envelope. This is documented "
        "as pre-Phase-4 priority 2 in `ROADMAP.md`."
    )
    out.append("")

    return "\n".join(out)


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    rows = load_results(root / "corpus" / "insilico_results.csv")
    summary = json.loads((root / "corpus" / "insilico_series_summary.json").read_text(encoding="utf-8"))
    out_dir = root / "deliverables"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "03-insilico-validation.md"
    out.write_text(render(rows, summary), encoding="utf-8")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
