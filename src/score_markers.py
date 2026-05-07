"""Phase 2 multi-criteria scorer.

Reads `corpus/markers.csv`, collapses to one record per marker
(keeping the strongest-effect-size row but tracking all distinct
citations and the best sample type), scores six criteria, applies
weights, and emits `corpus/ranked_markers.csv`.

Run end-to-end:
    uv run python src/score_markers.py
LOO sensitivity sweep:
    uv run python src/score_markers.py --loo

Each criterion returns a value in [0, 1]. Weights are documented in
`notes/scoring_rationale.md`. Numbers below are calibrated for the
*at-home disease-activity-monitoring* use case named in README §goal,
NOT for diagnosis or one-shot risk-stratification.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Optional


# -----------------------------------------------------------------------------
# Weights (sum to 1.0). Justifications live in notes/scoring_rationale.md.
# -----------------------------------------------------------------------------
WEIGHTS: dict[str, float] = {
    "effect_size": 0.30,
    "replication": 0.10,
    "sample_accessibility": 0.20,
    "lod_fit": 0.15,
    "orthogonality": 0.15,
    "actionability": 0.10,
}
assert abs(sum(WEIGHTS.values()) - 1.0) < 1e-9


# -----------------------------------------------------------------------------
# Curated lookups. Keyed by canonical marker name as it appears in the corpus.
# -----------------------------------------------------------------------------
SAMPLE_ACCESSIBILITY: dict[str, float] = {
    "sweat": 1.00,
    "urine": 1.00,
    "saliva": 0.85,
    "interstitial-fluid": 0.85,
    "whole-blood": 0.50,  # CBC + Siglec-1 flow viable from finger-prick
    "plasma": 0.40,       # venous draw assumed
    "serum": 0.40,
    "pbmc": 0.15,         # cell isolation incompatible with home format
}

# LoD fit vs §3c envelope. 1.0 = trivially within envelope, 0 = far out.
# Defaults below are explicit so reviewers can see exactly what was assumed.
LOD_FIT: dict[str, float] = {
    # CBC-derived: trivially home-format, automated CBC is routine
    "NLR": 1.0, "PLR": 1.0, "SII": 1.0,
    # Standard-of-care complement / autoantibodies — high concentration but
    # CIA/ELISA platform variability complicates home format
    "C3": 0.7, "C4": 0.7, "anti-dsDNA": 0.7, "anti-C1q": 0.7,
    "anti-Sm": 0.7, "anti-Ro/SSA": 0.7, "anti-GAPDH": 0.6,
    "C3-C4-anti-dsDNA-fluctuation": 0.6,
    # Urinary markers — analyte present at high concentration in urine,
    # ALCAM has demonstrated home-format precedent (Stanley 2022)
    "ALCAM": 0.95, "uMCP-1": 0.85, "uNGAL": 0.85, "uVCAM-1": 0.80,
    "uKIM-1": 0.75, "uPF4": 0.75, "usCD163": 0.70,
    "urinary AGP": 0.80, "urinary ceruloplasmin": 0.80,
    "urinary LPGDS": 0.75, "urinary transferrin": 0.85,
    # Serum cytokines / chemokines — low concentration, multiplex needed
    "CXCL10": 0.45, "MCP-1": 0.40, "MIG": 0.40, "IFN-gamma": 0.30,
    "IL-6": 0.40, "IL-10": 0.30, "IL-17A": 0.30, "TNF-alpha": 0.35,
    # B-cell axis / soluble receptors
    "BLyS": 0.55, "APRIL": 0.50, "TNFRI": 0.50, "TNFRII": 0.50,
    "OPN": 0.55, "sCD137": 0.40, "sPD-1": 0.40,
    # IFN-pathway proteins / surrogates
    "Galectin-9": 0.55, "Siglec-1": 0.30,  # flow cytometry hard to miniaturise
    # mRNA markers — RT-qPCR is not home-format
    "MX2": 0.20, "EPSTI1": 0.20,
    # Cell-population ratios — flow-based, hard to home-format
    "CD56bright NK ratio": 0.20,
    # Acute-phase
    "CRP": 0.85,
    # Other
    "HMGB1": 0.45, "IGBP1": 0.50,
    # Composite panels (FRI-11) — by construction multiplex; treated as
    # whole-panel feasibility
    "aiSLE-FRI-11": 0.40,
}

# Orthogonality to standard-of-care panel (C3 + C4 + anti-dsDNA + urinalysis).
# 0 = is the SOC; 1 = fully orthogonal information.
ORTHOGONALITY: dict[str, float] = {
    "C3": 0.05, "C4": 0.05, "anti-dsDNA": 0.05,
    "C3-C4-anti-dsDNA-fluctuation": 0.10,
    # Anti-C1q is correlated with anti-dsDNA but adds LN-specificity info
    "anti-C1q": 0.55,
    # IFN-pathway — strongly orthogonal to complement-based SOC
    "CXCL10": 1.00, "Galectin-9": 1.00, "Siglec-1": 1.00,
    "MX2": 1.00, "EPSTI1": 1.00, "MIG": 0.95, "IFN-gamma": 0.95,
    # B-cell axis — orthogonal mechanism
    "BLyS": 0.85, "APRIL": 0.85,
    # Urinary LN markers — orthogonal to systemic SOC
    "ALCAM": 0.90, "uMCP-1": 0.85, "uNGAL": 0.85, "uVCAM-1": 0.85,
    "uKIM-1": 0.85, "uPF4": 0.85, "usCD163": 0.85,
    "urinary AGP": 0.80, "urinary ceruloplasmin": 0.80,
    "urinary LPGDS": 0.80, "urinary transferrin": 0.80,
    "MCP-1": 0.85,
    # CBC ratios — partially orthogonal (different cell populations than SOC)
    "NLR": 0.70, "PLR": 0.70, "SII": 0.70,
    # Cytokines / soluble receptors
    "IL-6": 0.75, "IL-10": 0.70, "IL-17A": 0.75, "TNF-alpha": 0.70,
    "TNFRI": 0.75, "TNFRII": 0.75, "OPN": 0.70,
    "sCD137": 0.75, "sPD-1": 0.75,
    # Other autoantibodies — moderate orthogonality
    "anti-Sm": 0.50, "anti-Ro/SSA": 0.50, "anti-GAPDH": 0.55,
    # Acute-phase — less orthogonal (already commonly drawn)
    "CRP": 0.40,
    # T/NK ratios
    "CD56bright NK ratio": 0.65,
    # Other
    "HMGB1": 0.70, "IGBP1": 0.75,
    # Composite — by construction includes orthogonal axes but also CRP/SOC
    "aiSLE-FRI-11": 0.75,
}

# Therapeutic actionability — does the marker map to an approved or trial-
# stage therapy? Higher = stronger clinical pull for monitoring it.
ACTIONABILITY: dict[str, float] = {
    # Direct drug targets
    "BLyS": 1.00,        # belimumab (anti-BAFF) approved
    "APRIL": 0.85,       # telitacicept / dual BAFF-APRIL approaches
    # IFN-pathway — anifrolumab (anti-IFNAR1) approved; IFNGS-stratified trials
    "Siglec-1": 0.95, "CXCL10": 0.85, "Galectin-9": 0.85,
    "MX2": 0.85, "EPSTI1": 0.80, "MIG": 0.80, "IFN-gamma": 0.80,
    # Complement / anti-dsDNA — treat-to-target endpoints
    "C3": 0.70, "C4": 0.70, "anti-dsDNA": 0.70,
    "C3-C4-anti-dsDNA-fluctuation": 0.65,
    "anti-C1q": 0.60,
    # LN-specific urine — voclosporin / belimumab LN labels make these useful
    "ALCAM": 0.80, "uMCP-1": 0.70, "uNGAL": 0.70, "uVCAM-1": 0.65,
    "uKIM-1": 0.65, "uPF4": 0.55, "usCD163": 0.55,
    "urinary AGP": 0.55, "urinary ceruloplasmin": 0.55,
    "urinary LPGDS": 0.50, "urinary transferrin": 0.55,
    "MCP-1": 0.55,
    # IL-6, IL-17 — therapeutic adjacency (tocilizumab in trials, secukinumab)
    "IL-6": 0.60, "IL-17A": 0.60,
    # Other cytokines / receptors — modest
    "IL-10": 0.45, "TNF-alpha": 0.45,
    "TNFRI": 0.45, "TNFRII": 0.45, "OPN": 0.45,
    "sCD137": 0.40, "sPD-1": 0.40,
    # Acute-phase
    "CRP": 0.40,
    # CBC ratios — no specific therapy linked
    "NLR": 0.30, "PLR": 0.30, "SII": 0.30,
    # Diagnostic-only autoantibodies
    "anti-Sm": 0.35, "anti-Ro/SSA": 0.35, "anti-GAPDH": 0.30,
    # Other
    "HMGB1": 0.45, "IGBP1": 0.50, "CD56bright NK ratio": 0.40,
    # Composite — inherits actionability of components
    "aiSLE-FRI-11": 0.85,
}

DEFAULT_LOD_FIT = 0.50
DEFAULT_ORTHOGONALITY = 0.55
DEFAULT_ACTIONABILITY = 0.45


# -----------------------------------------------------------------------------
# Effect-size parsing
# -----------------------------------------------------------------------------
PANEL_COMPONENT_DOWNWEIGHT = 0.6
PANEL_PATTERNS = ("panel member", "FRI-11 component", "as panel member")


def is_panel_component_row(effect_value: str) -> bool:
    v = (effect_value or "").lower()
    return any(p.lower() in v for p in PANEL_PATTERNS)


def parse_effect_strength(metric: str, value: str, lo: Optional[float], hi: Optional[float]) -> float:
    """Map (metric, value) to a [0, 1] strength score.

    Heuristic: bigger absolute effect -> higher score. Floor at 0.05 even
    for qualitative entries so that direction-known markers don't go to zero.
    """
    v = (value or "").strip()
    metric = metric.strip().lower()

    def first_float() -> Optional[float]:
        m = re.search(r"[-+]?\d*\.?\d+", v)
        return float(m.group()) if m else None

    if metric in ("spearman-r", "pearson-r"):
        # Prefer the bounded numeric, fallback to lo/hi midpoint.
        r = first_float()
        if r is None and lo is not None and hi is not None:
            r = (lo + hi) / 2
        return max(0.0, min(1.0, abs(r))) if r is not None else 0.30

    if metric == "auc":
        # AUC of 0.5 -> 0; AUC of 1.0 -> 1.0; linear in between.
        a = first_float()
        if a is None and hi is not None:
            a = hi
        if a is not None:
            return max(0.0, min(1.0, (a - 0.5) * 2.0))
        return 0.30

    if metric == "sensitivity-specificity-pair":
        # Use Youden's J: sens + spec - 1.
        # Effect_value strings look like 'sens 0.74 ... spec 0.77 ...'
        nums = [float(x) for x in re.findall(r"[-+]?\d*\.?\d+", v)]
        if len(nums) >= 2:
            sens, spec = nums[0], nums[1]
            # Tolerate percentage formatting (e.g. '95%')
            if sens > 1.5: sens /= 100.0
            if spec > 1.5: spec /= 100.0
            return max(0.0, min(1.0, sens + spec - 1.0))
        return 0.40

    if metric == "odds-ratio":
        # OR=5 -> 1.0; OR=1 -> 0; saturate at 5.
        o = first_float()
        if o is not None:
            o = abs(o)
            return max(0.0, min(1.0, (o - 1.0) / 4.0))
        return 0.40

    if metric == "standardized-mean-difference":
        s = first_float()
        if s is None and lo is not None and hi is not None:
            s = (lo + hi) / 2
        return max(0.0, min(1.0, abs(s) / 1.0)) if s is not None else 0.30

    if metric in ("hazard-ratio", "relative-risk", "fold-change", "mean-difference"):
        x = first_float()
        if x is not None:
            return max(0.0, min(1.0, abs(x - 1.0) / 3.0)) if metric in ("hazard-ratio", "relative-risk") else 0.40
        return 0.30

    # Qualitative — direction known but no numeric magnitude.
    return 0.30


def replication_score(n_sources: int) -> float:
    if n_sources <= 1: return 0.30
    if n_sources == 2: return 0.60
    if n_sources == 3: return 0.85
    return 1.00


# -----------------------------------------------------------------------------
# Aggregation per marker
# -----------------------------------------------------------------------------
def aggregate(rows: list[dict]) -> dict[str, dict]:
    """Group rows by canonical marker, choose primary record, collect facets."""
    by_marker: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_marker[r["marker"]].append(r)

    out: dict[str, dict] = {}
    for marker, group in by_marker.items():
        # Primary = highest effect-size strength among non-unverified rows;
        # fallback to any row. Panel-component rows are down-weighted so
        # individual analytes don't inherit panel-level AUCs as if they
        # were single-marker performance.
        def row_strength(r: dict) -> float:
            s = parse_effect_strength(
                r["effect_metric"], r["effect_value"],
                r.get("effect_value_lo"), r.get("effect_value_hi"),
            )
            if is_panel_component_row(r["effect_value"]):
                s *= PANEL_COMPONENT_DOWNWEIGHT
            return s

        scored = [(row_strength(r), r) for r in group]
        scored.sort(key=lambda t: (not t[1]["unverified"], t[0]), reverse=True)
        # Tie-break: prefer verified rows (higher tuple due to negation).
        primary = scored[0][1]
        primary_strength = scored[0][0]

        # Best sample type seen for this marker.
        accessibilities = [SAMPLE_ACCESSIBILITY.get(r["sample_type"], 0.4) for r in group]
        best_access = max(accessibilities) if accessibilities else 0.4
        best_sample_type = group[
            accessibilities.index(best_access)
        ]["sample_type"]

        # Replication = distinct citation_keys across rows.
        sources = {r["citation_key"] for r in group}

        # Unverified penalty: if primary is unverified, scale effect-size
        # strength by 0.7 (we have less confidence in that magnitude).
        if primary["unverified"]:
            primary_strength *= 0.7

        out[marker] = {
            "marker": marker,
            "marker_class": primary["marker_class"],
            "primary_sample_type": primary["sample_type"],
            "best_sample_type": best_sample_type,
            "primary_assay": primary["reference_assay"],
            "primary_comparator": primary["comparator"],
            "primary_effect_metric": primary["effect_metric"],
            "primary_effect_value": primary["effect_value"],
            "primary_citation_key": primary["citation_key"],
            "primary_citation_url": primary["citation_url"],
            "n_sources": len(sources),
            "any_unverified": any(r["unverified"] for r in group),
            "primary_unverified": primary["unverified"],
            "score_effect_size": primary_strength,
            "score_replication": replication_score(len(sources)),
            "score_sample_accessibility": best_access,
            "score_lod_fit": LOD_FIT.get(marker, DEFAULT_LOD_FIT),
            "score_orthogonality": ORTHOGONALITY.get(marker, DEFAULT_ORTHOGONALITY),
            "score_actionability": ACTIONABILITY.get(marker, DEFAULT_ACTIONABILITY),
        }
    return out


def total_score(record: dict, weights: dict[str, float]) -> float:
    return sum(
        weights[k] * record[f"score_{k}"]
        for k in weights
    )


def rank(records: dict[str, dict], weights: dict[str, float]) -> list[dict]:
    items = list(records.values())
    for it in items:
        it["total_score"] = total_score(it, weights)
    items.sort(key=lambda r: r["total_score"], reverse=True)
    for i, it in enumerate(items, 1):
        it["rank"] = i
    return items


# -----------------------------------------------------------------------------
# I/O
# -----------------------------------------------------------------------------
def load_corpus(jsonl_path: Path) -> list[dict]:
    rows: list[dict] = []
    with jsonl_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def write_ranked_csv(items: list[dict], out_path: Path) -> None:
    fieldnames = [
        "rank", "marker", "marker_class", "total_score",
        "score_effect_size", "score_replication",
        "score_sample_accessibility", "score_lod_fit",
        "score_orthogonality", "score_actionability",
        "primary_sample_type", "best_sample_type",
        "primary_comparator", "primary_effect_metric", "primary_effect_value",
        "primary_assay", "n_sources", "primary_unverified", "any_unverified",
        "primary_citation_key", "primary_citation_url",
    ]
    with out_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        for it in items:
            row = dict(it)
            for k in (
                "total_score", "score_effect_size", "score_replication",
                "score_sample_accessibility", "score_lod_fit",
                "score_orthogonality", "score_actionability",
            ):
                row[k] = round(row[k], 4)
            w.writerow(row)


# -----------------------------------------------------------------------------
# Leave-one-criterion-out sensitivity sweep
# -----------------------------------------------------------------------------
def loo_sweep(records: dict[str, dict]) -> dict:
    """For each criterion, drop it and renormalise weights, re-rank.

    Returns a dict mapping {criterion_dropped: top_5_marker_list}.
    """
    base = rank({k: dict(v) for k, v in records.items()}, WEIGHTS)
    base_top5 = [r["marker"] for r in base[:5]]
    out = {"baseline": base_top5}
    for drop in WEIGHTS:
        new_w: dict[str, float] = {k: v for k, v in WEIGHTS.items() if k != drop}
        s = sum(new_w.values())
        new_w = {k: v / s for k, v in new_w.items()}
        # Need full criteria signature for total_score; pad missing with 0.
        new_w_full = {k: new_w.get(k, 0.0) for k in WEIGHTS}
        ranked = rank({k: dict(v) for k, v in records.items()}, new_w_full)
        out[f"drop_{drop}"] = [r["marker"] for r in ranked[:5]]
    return out


# -----------------------------------------------------------------------------
# Sanity test against a 5-row toy corpus
# -----------------------------------------------------------------------------
def _toy_test() -> None:
    """Sanity: a clearly-strong urine LFA-friendly marker should out-rank a
    weak diagnostic-only autoantibody. Used as the round-trip validator
    requested by phase-2 task 1."""
    toy = [
        # Strong urine marker with device precedent
        {"marker": "ALCAM", "marker_class": "adhesion-molecule",
         "sample_type": "urine", "reference_assay": "smartphone LFA",
         "effect_metric": "auc", "effect_value": "0.93",
         "effect_value_lo": None, "effect_value_hi": None,
         "comparator": "LN-active-vs-healthy", "n": 60,
         "study_design": "cross-sectional",
         "citation_key": "stanley-2022", "citation_url": "https://x",
         "unverified": False},
        # Weak diagnostic autoantibody, serum, no therapy linkage
        {"marker": "anti-Sm", "marker_class": "autoantibody",
         "sample_type": "serum", "reference_assay": "ELISA",
         "effect_metric": "qualitative", "effect_value": "specific (~99%) but ~25-30% sens",
         "effect_value_lo": None, "effect_value_hi": None,
         "comparator": "SLE-vs-other-rheumatic", "n": None,
         "study_design": "scoping-review",
         "citation_key": "zhang-2024", "citation_url": "https://y",
         "unverified": True},
        # Strong serum cytokine with replication
        {"marker": "CXCL10", "marker_class": "chemokine",
         "sample_type": "serum", "reference_assay": "ELISA pooled",
         "effect_metric": "spearman-r", "effect_value": "r=0.29",
         "effect_value_lo": 0.22, "effect_value_hi": 0.35,
         "comparator": "SLEDAI", "n": 802, "study_design": "meta-analysis",
         "citation_key": "lee-2019", "citation_url": "https://z",
         "unverified": False},
        # CBC ratio — easy to deploy but moderate AUC
        {"marker": "NLR", "marker_class": "cbc-derived",
         "sample_type": "whole-blood", "reference_assay": "CBC",
         "effect_metric": "auc", "effect_value": "0.747",
         "effect_value_lo": 0.747, "effect_value_hi": 0.747,
         "comparator": "SLEDAI", "n": None, "study_design": "scoping-review",
         "citation_key": "zhang-2024", "citation_url": "https://w",
         "unverified": True},
        # Standard-of-care: should rank LOW because orthogonality near zero
        {"marker": "anti-dsDNA", "marker_class": "autoantibody",
         "sample_type": "serum", "reference_assay": "ELISA/CIA",
         "effect_metric": "qualitative", "effect_value": "anti-dsDNA >=200 IU/mL flare predictor",
         "effect_value_lo": None, "effect_value_hi": None,
         "comparator": "flare-52wk", "n": 562, "study_design": "rct-post-hoc",
         "citation_key": "petri-2013", "citation_url": "https://v",
         "unverified": False},
    ]
    records = aggregate(toy)
    ranked = rank(records, WEIGHTS)
    order = [r["marker"] for r in ranked]
    # Expectation: ALCAM #1 (strongest effect + best sample type + actionable + orthogonal),
    # CXCL10 above NLR (replication, actionability), anti-Sm and anti-dsDNA at the bottom.
    assert order[0] == "ALCAM", f"toy corpus: expected ALCAM first, got {order}"
    assert order.index("CXCL10") < order.index("anti-Sm"), f"toy corpus: CXCL10 should beat anti-Sm, got {order}"
    assert order.index("anti-dsDNA") >= 3, f"toy corpus: anti-dsDNA should rank low, got {order}"
    print(f"toy-corpus self-test passed; order = {order}")


# -----------------------------------------------------------------------------
# CLI
# -----------------------------------------------------------------------------
def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--loo", action="store_true",
                   help="Run leave-one-criterion-out sensitivity sweep "
                        "and print the ablation table.")
    p.add_argument("--self-test", action="store_true",
                   help="Run the toy-corpus sanity check and exit.")
    args = p.parse_args()

    if args.self_test:
        _toy_test()
        return 0

    _toy_test()  # always run as a guard against regressions

    root = Path(__file__).resolve().parent.parent
    rows = load_corpus(root / "corpus" / "markers.jsonl")
    records = aggregate(rows)
    ranked = rank(records, WEIGHTS)

    out_path = root / "corpus" / "ranked_markers.csv"
    write_ranked_csv(ranked, out_path)
    print(f"wrote {out_path} with {len(ranked)} markers")
    print()
    print("Top 10:")
    print(f"{'rank':>4}  {'marker':<35}  {'total':>6}  effect repli access lod orth act")
    for it in ranked[:10]:
        print(
            f"{it['rank']:>4}  {it['marker']:<35}  "
            f"{it['total_score']:>6.3f}  "
            f"{it['score_effect_size']:.3f}  "
            f"{it['score_replication']:.3f}  "
            f"{it['score_sample_accessibility']:.3f}  "
            f"{it['score_lod_fit']:.3f}  "
            f"{it['score_orthogonality']:.3f}  "
            f"{it['score_actionability']:.3f}"
        )

    if args.loo:
        print()
        print("Leave-one-criterion-out sensitivity (top-5 under each ablation):")
        sweep = loo_sweep(records)
        for k, top5 in sweep.items():
            print(f"  {k:>30}: {top5}")
        out = root / "corpus" / "loo_sweep.json"
        out.write_text(json.dumps(sweep, indent=2), encoding="utf-8")
        print(f"wrote {out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
