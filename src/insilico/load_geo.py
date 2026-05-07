"""Phase 3 in-silico validation pipeline.

Reads pre-downloaded GEO series_matrix.txt.gz files plus GPL platform
annotations from `data/geo/`, parses sample metadata, classifies each
sample as SLE / healthy, and computes per-marker log2 fold-change and
Wilcoxon p-values for the mRNA-mappable subset of the Phase 2 top
ranking.

Output: `corpus/insilico_results.csv` — one row per (series × gene),
plus a literature-direction comparison column.

Run end-to-end:
    uv run python -m src.insilico.load_geo

Series matrix files are NOT committed; rebuild via:
    cd data/geo
    curl -sLO https://ftp.ncbi.nlm.nih.gov/geo/series/GSE39nnn/GSE39088/matrix/GSE39088_series_matrix.txt.gz
    curl -sLO https://ftp.ncbi.nlm.nih.gov/geo/series/GSE49nnn/GSE49454/matrix/GSE49454_series_matrix.txt.gz
    curl -sLO https://ftp.ncbi.nlm.nih.gov/geo/series/GSE65nnn/GSE65391/matrix/GSE65391_series_matrix.txt.gz
    curl -sLO https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL570/annot/GPL570.annot.gz
    curl -sLO https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL10nnn/GPL10558/annot/GPL10558.annot.gz
"""

from __future__ import annotations

import csv
import gzip
import io
import json
import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Optional

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu


# Markers we want to test, with the canonical gene symbol(s) used in
# GPL annotations. mRNA-mappable subset of the top-of-ranking corpus
# plus the IFN module gene set (LANDSCAPE §3a anchor).
TARGET_GENES: dict[str, list[str]] = {
    # Direct corpus markers
    "CXCL10": ["CXCL10"],
    "MX2": ["MX2"],
    "EPSTI1": ["EPSTI1"],
    "MCP-1": ["CCL2"],
    "BLyS/BAFF": ["TNFSF13B"],
    "APRIL": ["TNFSF13"],
    "MIG": ["CXCL9"],
    "IFN-gamma": ["IFNG"],
    "IL-6": ["IL6"],
    "IL-10": ["IL10"],
    "IL-17A": ["IL17A"],
    "TNF-alpha": ["TNF"],
    "OPN": ["SPP1"],
    "TNFRI": ["TNFRSF1A"],
    "TNFRII": ["TNFRSF1B"],
    "Galectin-9": ["LGALS9"],
    "Siglec-1": ["SIGLEC1"],
    "HMGB1": ["HMGB1"],
    "MX1": ["MX1"],         # canonical IFN signature gene
    "IFI27": ["IFI27"],
    "IFI44": ["IFI44"],
    "IFI44L": ["IFI44L"],
    "ISG15": ["ISG15"],
    "OAS1": ["OAS1"],
    "OAS2": ["OAS2"],
    "OAS3": ["OAS3"],
    "RSAD2": ["RSAD2"],     # viperin, IFN-inducible
    "USP18": ["USP18"],     # IFN-inducible
}

# Direction hypothesis from corpus / literature: "+" expected up in SLE
# vs healthy, "-" expected down, "?" mixed/unknown.
LITERATURE_DIRECTION: dict[str, str] = {
    "CXCL10": "+",
    "MX2": "+", "MX1": "+",
    "EPSTI1": "+",
    "MCP-1": "+",
    "BLyS/BAFF": "+",
    "APRIL": "-",   # Stohl 2004 inverse with activity (but vs healthy may be different)
    "MIG": "+", "IFN-gamma": "+",
    "IL-6": "+", "IL-10": "+", "IL-17A": "+", "TNF-alpha": "+",
    "OPN": "+", "TNFRI": "+", "TNFRII": "+",
    "Galectin-9": "+", "Siglec-1": "+",
    "HMGB1": "+",
    "IFI27": "+", "IFI44": "+", "IFI44L": "+",
    "ISG15": "+", "OAS1": "+", "OAS2": "+", "OAS3": "+",
    "RSAD2": "+", "USP18": "+",
}


@dataclass
class Series:
    geo_id: str
    platform: str
    expr: pd.DataFrame   # rows = probes, cols = samples
    is_sle: pd.Series    # bool series, indexed by sample id
    metadata: dict[str, list[str]]


# -----------------------------------------------------------------------------
# Series matrix parsing
# -----------------------------------------------------------------------------
def parse_series_matrix(path: Path) -> tuple[dict[str, list[str]], pd.DataFrame]:
    """Parse a GEO series_matrix.txt.gz file.

    Returns (metadata, expression_df). Metadata keys are stripped of the
    leading '!' and lower-cased; values are lists of strings (one per
    sample, in the same order as the expression columns).
    """
    metadata: dict[str, list[str]] = defaultdict(list)
    in_table = False
    expression_lines: list[str] = []
    headers: Optional[list[str]] = None

    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            if line.startswith("!series_matrix_table_begin"):
                in_table = True
                continue
            if line.startswith("!series_matrix_table_end"):
                in_table = False
                continue
            if in_table:
                expression_lines.append(line)
                continue
            if line.startswith("!Sample_") or line.startswith("!sample_"):
                parts = line.split("\t")
                key = parts[0].lstrip("!").lower()
                vals = [p.strip().strip('"') for p in parts[1:]]
                # Multiple lines may have the same key (e.g.
                # "characteristics_ch1" repeats). Append a tag.
                if key in metadata:
                    metadata[f"{key}__{sum(1 for k in metadata if k.startswith(key))}"] = vals
                else:
                    metadata[key] = vals

    if not expression_lines:
        raise RuntimeError(f"No expression table found in {path}")

    # First line = header (probe_id\tGSM1\tGSM2...)
    expr_df = pd.read_csv(
        io.StringIO("\n".join(expression_lines)),
        sep="\t",
        index_col=0,
        na_values=["", "NA", "null"],
    )
    # Some matrix files quote sample IDs; strip
    expr_df.columns = [c.strip().strip('"') for c in expr_df.columns]
    return dict(metadata), expr_df


def classify_sle(metadata: dict[str, list[str]]) -> pd.Series:
    """Best-effort SLE/healthy classifier from sample metadata strings.

    Returns a boolean series indexed by sample (True = SLE). NaN for
    samples that can't be classified confidently.
    """
    sample_ids = metadata["sample_geo_accession"]
    n = len(sample_ids)

    # Concatenate every known characteristic field per sample; lowercase.
    blobs: list[str] = ["" for _ in range(n)]
    for k, vals in metadata.items():
        if k.startswith("sample_characteristics_ch1") or k in (
            "sample_source_name_ch1", "sample_title", "sample_description"
        ):
            for i, v in enumerate(vals[:n]):
                blobs[i] += " | " + str(v).lower()

    cls = []
    for blob in blobs:
        if not blob:
            cls.append(np.nan)
            continue
        is_healthy = any(
            kw in blob
            for kw in (
                "healthy", "control donor", "healthy control",
                "normal donor", "control:", "ctrl",
                "disease state: control", "disease: control",
                "disease state: healthy",
            )
        )
        is_sle = any(
            kw in blob
            for kw in (
                "sle", "lupus", "systemic lupus",
                "disease state: sle",
            )
        ) and not is_healthy
        if is_healthy:
            cls.append(False)
        elif is_sle:
            cls.append(True)
        else:
            cls.append(np.nan)
    return pd.Series(cls, index=sample_ids)


# -----------------------------------------------------------------------------
# Platform annotation parsing
# -----------------------------------------------------------------------------
def parse_gpl_annot(path: Path) -> dict[str, list[str]]:
    """Parse a GEO platform annot.gz file (SOFT-format with header).

    Returns gene_symbol -> [probe_ids].
    """
    out: dict[str, list[str]] = defaultdict(list)
    in_table = False
    cols: Optional[dict[str, int]] = None

    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            if line.startswith("!platform_table_begin"):
                in_table = True
                continue
            if line.startswith("!platform_table_end"):
                in_table = False
                break
            if not in_table:
                continue
            parts = line.split("\t")
            if cols is None:
                cols = {h.strip(): i for i, h in enumerate(parts)}
                # Identify probe ID and gene symbol columns; SOFT annot
                # uses 'ID' and 'Gene symbol'.
                continue
            probe_id = parts[cols.get("ID", 0)].strip()
            sym_col = cols.get("Gene symbol")
            if sym_col is None:
                continue
            sym_field = parts[sym_col].strip() if sym_col < len(parts) else ""
            if not sym_field or sym_field == "---":
                continue
            # Multi-symbol entries are sometimes /// separated.
            for sym in re.split(r"\s*///\s*", sym_field):
                sym = sym.strip()
                if sym:
                    out[sym].append(probe_id)
    return dict(out)


# -----------------------------------------------------------------------------
# Differential expression
# -----------------------------------------------------------------------------
def gene_de(expr: pd.DataFrame, probes: list[str], is_sle: pd.Series) -> dict:
    """For a set of probes mapping to one gene, compute SLE vs healthy
    log2 fold-change and Wilcoxon p (min over probes, with FDR-friendly
    aggregation via the most-significant probe).
    """
    valid_probes = [p for p in probes if p in expr.index]
    if not valid_probes:
        return {"n_probes": 0, "log2fc": None, "p": None, "best_probe": None}

    # Sample subsets. is_sle is an object-dtype Series with True / False /
    # NaN, so use explicit equality (not `is True`, which matches Python
    # singletons only and silently drops everything from a numpy-backed
    # series).
    cols = [c for c in expr.columns if c in is_sle.index]
    sle_cols = [c for c in cols if is_sle.get(c) == True]      # noqa: E712
    hc_cols  = [c for c in cols if is_sle.get(c) == False]     # noqa: E712
    if len(sle_cols) < 3 or len(hc_cols) < 3:
        return {"n_probes": len(valid_probes), "log2fc": None, "p": None,
                "best_probe": None,
                "n_sle": len(sle_cols), "n_hc": len(hc_cols)}

    best = None
    for probe in valid_probes:
        row = expr.loc[probe, cols]
        # Many GEO matrices are already log2-transformed; check by
        # max value heuristic.
        x_sle = pd.to_numeric(row[sle_cols], errors="coerce").dropna().values
        x_hc = pd.to_numeric(row[hc_cols], errors="coerce").dropna().values
        if len(x_sle) < 3 or len(x_hc) < 3:
            continue
        # Heuristic: if values look like raw expression (max > 50),
        # log2-transform on the fly.
        if np.nanmax(np.concatenate([x_sle, x_hc])) > 50:
            x_sle = np.log2(np.clip(x_sle, 1e-3, None))
            x_hc = np.log2(np.clip(x_hc, 1e-3, None))
        log2fc = float(np.median(x_sle) - np.median(x_hc))
        try:
            stat, p = mannwhitneyu(x_sle, x_hc, alternative="two-sided")
        except ValueError:
            p = 1.0
        rec = {
            "probe": probe,
            "log2fc": log2fc,
            "p": float(p),
            "n_sle": int(len(x_sle)),
            "n_hc": int(len(x_hc)),
        }
        if best is None or abs(rec["log2fc"]) > abs(best["log2fc"]):
            best = rec
    if best is None:
        return {"n_probes": len(valid_probes), "log2fc": None, "p": None,
                "best_probe": None}
    return {
        "n_probes": len(valid_probes),
        "log2fc": best["log2fc"],
        "p": best["p"],
        "best_probe": best["probe"],
        "n_sle": best["n_sle"],
        "n_hc": best["n_hc"],
    }


def direction_agreement(expected: str, log2fc: Optional[float], p: Optional[float],
                        p_thresh: float = 0.05, fc_thresh: float = 0.10) -> str:
    """Direction-agreement label.

    `null` means the gene either failed significance or has log2FC below
    `fc_thresh` in absolute value (treated as biologically negligible
    even when p < 0.05 — this catches Illumina-probe floor cases where
    median(SLE) = median(healthy) but the rank-sum is significant).
    """
    if log2fc is None or p is None:
        return "no-data"
    if p > p_thresh or abs(log2fc) < fc_thresh:
        return "null"
    obs = "+" if log2fc > 0 else "-"
    if expected == "?":
        return f"signal-{obs}"
    if obs == expected:
        return "concordant"
    return "opposite-sign"


# -----------------------------------------------------------------------------
# Pipeline
# -----------------------------------------------------------------------------
SERIES_SPECS = [
    ("GSE39088", "GPL570",   "GSE39088_series_matrix.txt.gz", "GPL570_annot.gz"),
    ("GSE49454", "GPL10558", "GSE49454_series_matrix.txt.gz", "GPL10558_annot.gz"),
    ("GSE65391", "GPL10558", "GSE65391_series_matrix.txt.gz", "GPL10558_annot.gz"),
]


def run() -> int:
    root = Path(__file__).resolve().parents[2]
    data = root / "data" / "geo"
    out_rows: list[dict] = []
    series_summary: list[dict] = []

    annot_cache: dict[str, dict[str, list[str]]] = {}

    for geo_id, gpl, matrix_fn, annot_fn in SERIES_SPECS:
        matrix_path = data / matrix_fn
        annot_path = data / annot_fn
        if not matrix_path.exists():
            print(f"[skip] {geo_id}: missing {matrix_path}")
            continue
        if not annot_path.exists():
            print(f"[skip] {geo_id}: missing {annot_path}")
            continue

        print(f"[load] {geo_id} ({gpl}) ...")
        meta, expr = parse_series_matrix(matrix_path)
        is_sle = classify_sle(meta)
        n_sle = int((is_sle == True).sum())   # noqa: E712
        n_hc = int((is_sle == False).sum())   # noqa: E712
        n_unk = int(is_sle.isna().sum())
        print(f"       {expr.shape[0]} probes x {expr.shape[1]} samples; "
              f"SLE={n_sle}, healthy={n_hc}, unclassified={n_unk}")

        if gpl not in annot_cache:
            print(f"[load] {gpl} annotation ...")
            annot_cache[gpl] = parse_gpl_annot(annot_path)
        gene_to_probes = annot_cache[gpl]

        # Per-gene DE
        for marker, syms in TARGET_GENES.items():
            probes: list[str] = []
            for s in syms:
                probes.extend(gene_to_probes.get(s, []))
            probes = list(dict.fromkeys(probes))  # dedupe, preserve order
            de = gene_de(expr, probes, is_sle)
            row = {
                "series": geo_id,
                "platform": gpl,
                "marker": marker,
                "gene_symbols": ";".join(syms),
                "n_probes_total": len(probes),
                "n_probes_in_matrix": de.get("n_probes", 0),
                "best_probe": de.get("best_probe"),
                "log2fc": de.get("log2fc"),
                "p_wilcoxon": de.get("p"),
                "n_sle": de.get("n_sle", n_sle),
                "n_hc": de.get("n_hc", n_hc),
                "expected_direction": LITERATURE_DIRECTION.get(marker, "?"),
                "agreement": direction_agreement(
                    LITERATURE_DIRECTION.get(marker, "?"),
                    de.get("log2fc"), de.get("p"),
                ),
            }
            out_rows.append(row)

        series_summary.append({
            "series": geo_id,
            "platform": gpl,
            "n_samples": expr.shape[1],
            "n_probes": expr.shape[0],
            "n_sle": n_sle,
            "n_hc": n_hc,
            "n_unclassified": n_unk,
        })

    out_csv = root / "corpus" / "insilico_results.csv"
    fieldnames = [
        "series", "platform", "marker", "gene_symbols",
        "n_probes_total", "n_probes_in_matrix", "best_probe",
        "log2fc", "p_wilcoxon", "n_sle", "n_hc",
        "expected_direction", "agreement",
    ]
    with out_csv.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in out_rows:
            for k in ("log2fc", "p_wilcoxon"):
                if r.get(k) is not None:
                    r[k] = round(r[k], 6)
            w.writerow(r)
    print(f"\nwrote {out_csv} ({len(out_rows)} rows)")

    out_json = root / "corpus" / "insilico_series_summary.json"
    out_json.write_text(json.dumps(series_summary, indent=2), encoding="utf-8")
    print(f"wrote {out_json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
