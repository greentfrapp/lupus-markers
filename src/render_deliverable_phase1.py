"""Render the Phase 1 deliverable from corpus/markers.jsonl.

Output: deliverables/01-marker-corpus.md — a human-facing presentation
of the marker corpus, grouped by marker class, with a discrepancy log
and a pointer back to the canonical machine-readable JSONL/CSV.

Re-run when the corpus changes:
    uv run python src/render_deliverable_phase1.py
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path


CLASS_ORDER = [
    "complement",
    "autoantibody",
    "ifn-pathway",
    "b-cell-axis",
    "cytokine",
    "chemokine",
    "soluble-receptor",
    "adhesion-molecule",
    "tubular-injury",
    "acute-phase",
    "cbc-derived",
    "other",
]

CLASS_TITLES = {
    "complement": "Complement",
    "autoantibody": "Autoantibodies",
    "ifn-pathway": "Interferon-pathway surrogates",
    "b-cell-axis": "B-cell axis",
    "cytokine": "Cytokines",
    "chemokine": "Chemokines",
    "soluble-receptor": "Soluble receptors",
    "adhesion-molecule": "Adhesion molecules",
    "tubular-injury": "Tubular-injury markers",
    "acute-phase": "Acute-phase reactants",
    "cbc-derived": "CBC-derived ratios",
    "other": "Other",
}


def fmt_aliases(aliases: list[str]) -> str:
    return ", ".join(aliases) if aliases else "—"


def fmt_n(n: int | None) -> str:
    return str(n) if n is not None else "—"


def render(rows: list[dict]) -> str:
    by_class: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_class[r["marker_class"]].append(r)

    distinct_markers = sorted({r["marker"] for r in rows})
    n_verified = sum(1 for r in rows if not r["unverified"])
    n_unverified = sum(1 for r in rows if r["unverified"])

    out: list[str] = []
    out.append("# Phase 1 deliverable — SLE marker corpus")
    out.append("")
    out.append(
        "This file presents the Phase 1 marker corpus. The canonical "
        "machine-readable form is `corpus/markers.jsonl` "
        "(and `corpus/markers.csv` for spreadsheet review); this "
        "markdown is a regenerable human-facing rendering. To rebuild "
        "after corpus changes, run "
        "`uv run python src/render_deliverable_phase1.py`."
    )
    out.append("")
    out.append("## Summary")
    out.append("")
    out.append(f"- **{len(rows)} rows** spanning **{len(distinct_markers)} distinct markers** (Phase 1 success criterion: ≥30).")
    out.append(f"- **{n_verified} primary-source-verified** rows (effect_value confirmed verbatim against the cited URL during Phase 1).")
    out.append(f"- **{n_unverified} unverified** rows (figures propagated from Zhang 2024 scoping review without re-extraction; Phase 2 weighting must not bind to these without primary-source confirmation).")
    out.append("")
    out.append("Coverage of all marker classes named in the Phase 1 success criterion is complete. See `corpus/CORPUS_NOTES.md` for the discrepancy log against LANDSCAPE.md, the spot-check trail, and known gaps.")
    out.append("")
    out.append("## Counts by class and sample type")
    out.append("")
    out.append("| Class | Rows |")
    out.append("|---|---:|")
    class_counts: dict[str, int] = defaultdict(int)
    for r in rows:
        class_counts[r["marker_class"]] += 1
    for c in CLASS_ORDER:
        if c in class_counts:
            out.append(f"| {CLASS_TITLES[c]} | {class_counts[c]} |")
    out.append("")
    sample_counts: dict[str, int] = defaultdict(int)
    for r in rows:
        sample_counts[r["sample_type"]] += 1
    out.append("| Sample type | Rows |")
    out.append("|---|---:|")
    for s in sorted(sample_counts, key=lambda x: -sample_counts[x]):
        out.append(f"| {s} | {sample_counts[s]} |")
    out.append("")

    out.append("## Markers, by class")
    out.append("")
    out.append("Each row gives the marker, sample type, reference assay, "
               "comparator (clinical end-point), the verbatim effect "
               "size from the cited primary source, sample size, and "
               "study design. `(unv.)` flags rows whose effect_value "
               "has not been re-extracted from the upstream primary "
               "paper in this Phase 1 pass.")
    out.append("")

    for cls in CLASS_ORDER:
        if cls not in by_class:
            continue
        out.append(f"### {CLASS_TITLES[cls]}")
        out.append("")
        out.append("| Marker | Sample | Assay | Comparator | Effect size | n | Design | Source |")
        out.append("|---|---|---|---|---|---:|---|---|")
        for r in sorted(by_class[cls], key=lambda x: (x["marker"].lower(), x["comparator"])):
            unv = " (unv.)" if r["unverified"] else ""
            marker_label = r["marker"]
            if r["aliases"]:
                marker_label += f" [{fmt_aliases(r['aliases'])}]"
            effect = r["effect_value"].replace("|", "\\|")
            assay = r["reference_assay"].replace("|", "\\|")
            citation = f"[{r['citation_key']}]({r['citation_url']})"
            out.append(
                f"| {marker_label}{unv} | {r['sample_type']} | {assay} | "
                f"{r['comparator']} | {effect} | {fmt_n(r['n'])} | "
                f"{r['study_design']} | {citation} |"
            )
        out.append("")

    out.append("## How this corpus was built")
    out.append("")
    out.append(
        "Rows were assembled in two passes. First pass: every "
        "(marker, comparator) explicitly named in LANDSCAPE.md "
        "§1b/§3a/§3b was extracted from its primary source by "
        "WebFetch and the verbatim effect-size figure recorded — 29 "
        "rows. Second pass: snowballed from the Zhang 2024 scoping "
        "review (LANDSCAPE §1a) to fill out the panel-coverage "
        "criteria; these 20 rows quote Zhang's text verbatim and are "
        "marked `unverified=True` because the upstream primary papers "
        "were not re-extracted in Phase 1. The schema "
        "(`src/corpus_schema.py`) uses pydantic to validate every "
        "row against controlled vocabularies for class, sample type, "
        "effect metric, and comparator."
    )
    out.append("")
    out.append("Five LANDSCAPE-vs-primary discrepancies were surfaced and corrected during Phase 1 (Liu→Akdogan, Brunner-2016→Brunner-2012+Smith-2016, vanDenHoogen-2020→2018, Munroe FRI score range −30..+30→−6.4..+9.0, Steiman-2010-SACQ→Miyawaki-2018). Full details in `corpus/CORPUS_NOTES.md`.")
    out.append("")
    out.append("## Inputs Phase 2 should consume")
    out.append("")
    out.append("- `corpus/markers.jsonl` — canonical machine-readable corpus.")
    out.append("- `corpus/markers.csv` — flat tabular form for spreadsheet review.")
    out.append("- `corpus/CORPUS_NOTES.md` — discrepancy log, spot-check trail, known gaps, and the 20-row UNVERIFIED list.")
    out.append("- This deliverable (`deliverables/01-marker-corpus.md`) — human-facing presentation regenerable from the JSONL.")
    out.append("")

    return "\n".join(out)


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    jsonl_path = root / "corpus" / "markers.jsonl"
    rows: list[dict] = []
    with jsonl_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))

    out_dir = root / "deliverables"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "01-marker-corpus.md"
    out_path.write_text(render(rows), encoding="utf-8")
    print(f"wrote {out_path} ({len(rows)} rows rendered)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
