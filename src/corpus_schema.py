"""Schema for the SLE biomarker corpus (Phase 1 deliverable).

One MarkerRow per (marker, comparator, primary_source) triple. Multiple
rows per marker are expected — e.g. CXCL10 has both a serum-vs-SLEDAI
row and a urine-vs-renal-SLEDAI row.

Run as a script to round-trip the embedded sample rows through the
schema and emit them as JSONL on stdout.
"""

from __future__ import annotations

import json
import sys
from typing import Literal, Optional

from pydantic import BaseModel, Field, HttpUrl, field_validator


MarkerClass = Literal[
    "complement",
    "autoantibody",
    "ifn-pathway",
    "b-cell-axis",
    "cbc-derived",
    "acute-phase",
    "cytokine",
    "chemokine",
    "soluble-receptor",
    "adhesion-molecule",
    "tubular-injury",
    "other",
]

SampleType = Literal[
    "serum",
    "plasma",
    "urine",
    "whole-blood",
    "pbmc",
    "sweat",
    "interstitial-fluid",
    "saliva",
]

EffectMetric = Literal[
    "spearman-r",
    "pearson-r",
    "auc",
    "sensitivity",
    "specificity",
    "sensitivity-specificity-pair",
    "odds-ratio",
    "hazard-ratio",
    "relative-risk",
    "fold-change",
    "mean-difference",
    "standardized-mean-difference",
    "qualitative",
]

Comparator = Literal[
    "SLEDAI",
    "SLEDAI-2K",
    "SELENA-SLEDAI",
    "renal-SLEDAI",
    "BILAG",
    "BILAG-2004",
    "flare-12wk",
    "flare-52wk",
    "flare-any",
    "LN-active-vs-inactive",
    "LN-active-vs-healthy",
    "LN-vs-non-LN-SLE",
    "SLE-vs-healthy",
    "SLE-vs-other-rheumatic",
    "SRI-response",
]

StudyDesign = Literal[
    "meta-analysis",
    "systematic-review",
    "prospective-cohort",
    "retrospective-cohort",
    "cross-sectional",
    "case-control",
    "rct-post-hoc",
    "longitudinal-cohort",
    "scoping-review",
]


class MarkerRow(BaseModel):
    marker: str
    aliases: list[str] = Field(default_factory=list)
    marker_class: MarkerClass
    sample_type: SampleType
    reference_assay: str = Field(
        description="Assay used in the cited primary source (e.g. ELISA, CIA, LFA, flow cytometry, CBC, RT-qPCR)."
    )
    effect_metric: EffectMetric
    effect_value: str = Field(
        description="Verbatim numeric figure as reported in the primary source. Use a string to preserve units, ranges, and CI formatting."
    )
    effect_value_lo: Optional[float] = None
    effect_value_hi: Optional[float] = None
    comparator: Comparator
    n: Optional[int] = Field(default=None, description="Total sample size in the study (or pooled n for a meta-analysis).")
    study_design: StudyDesign
    citation_key: str = Field(description="Short author-year key, e.g. 'lee-2019'.")
    citation_url: HttpUrl
    citation_title: str
    citation_year: int
    citation_venue: str
    direction: Literal["positive", "inverse", "biphasic", "n/a"] = "n/a"
    unverified: bool = Field(
        default=False,
        description="True when the effect value is carried over from LANDSCAPE without re-confirmation against the primary text.",
    )
    notes: str = ""

    @field_validator("citation_year")
    @classmethod
    def _year_in_range(cls, v: int) -> int:
        if v < 1980 or v > 2030:
            raise ValueError(f"citation_year out of plausible range: {v}")
        return v


class Corpus(BaseModel):
    rows: list[MarkerRow]

    def by_class(self) -> dict[str, int]:
        counts: dict[str, int] = {}
        for r in self.rows:
            counts[r.marker_class] = counts.get(r.marker_class, 0) + 1
        return counts

    def by_sample(self) -> dict[str, int]:
        counts: dict[str, int] = {}
        for r in self.rows:
            counts[r.sample_type] = counts.get(r.sample_type, 0) + 1
        return counts

    def distinct_markers(self) -> set[str]:
        return {r.marker for r in self.rows}


SAMPLE_ROWS: list[dict] = [
    {
        "marker": "CXCL10",
        "aliases": ["IP-10"],
        "marker_class": "chemokine",
        "sample_type": "serum",
        "reference_assay": "ELISA",
        "effect_metric": "spearman-r",
        "effect_value": "0.29 (95% CI 0.22-0.35)",
        "effect_value_lo": 0.22,
        "effect_value_hi": 0.35,
        "comparator": "SLEDAI",
        "n": None,
        "study_design": "meta-analysis",
        "citation_key": "lee-2019",
        "citation_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6801540/",
        "citation_title": "Interferon-Inducible Protein 10 and Disease Activity in Systemic Lupus Erythematosus and Lupus Nephritis: A Systematic Review and Meta-Analysis",
        "citation_year": 2019,
        "citation_venue": "Cells",
        "direction": "positive",
    },
    {
        "marker": "anti-C1q",
        "aliases": [],
        "marker_class": "autoantibody",
        "sample_type": "serum",
        "reference_assay": "ELISA",
        "effect_metric": "sensitivity-specificity-pair",
        "effect_value": "sens 0.74 / spec 0.77 (AUC 0.84)",
        "comparator": "LN-active-vs-inactive",
        "n": 2502,
        "study_design": "meta-analysis",
        "citation_key": "yin-2012",
        "citation_url": "https://pubmed.ncbi.nlm.nih.gov/22777943/",
        "citation_title": "Diagnostic value of serum anti-C1q antibodies in patients with lupus nephritis: a meta-analysis",
        "citation_year": 2012,
        "citation_venue": "Lupus",
        "direction": "positive",
    },
    {
        "marker": "BLyS",
        "aliases": ["BAFF", "TNFSF13B"],
        "marker_class": "b-cell-axis",
        "sample_type": "serum",
        "reference_assay": "ELISA",
        "effect_metric": "qualitative",
        "effect_value": "BLyS >=2 ng/mL: independent flare predictor on 2 of 3 flare indices at week 52 (multivariate)",
        "comparator": "flare-52wk",
        "n": 562,
        "study_design": "rct-post-hoc",
        "citation_key": "petri-2013",
        "citation_url": "https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/art.37995",
        "citation_title": "Baseline Predictors of Systemic Lupus Erythematosus Flares: Data From the Combined Placebo Groups in the Phase III Belimumab Trials",
        "citation_year": 2013,
        "citation_venue": "Arthritis & Rheumatism",
        "direction": "positive",
    },
    {
        "marker": "ALCAM",
        "aliases": ["CD166"],
        "marker_class": "adhesion-molecule",
        "sample_type": "urine",
        "reference_assay": "smartphone-read lateral-flow",
        "effect_metric": "auc",
        "effect_value": "0.93",
        "comparator": "LN-active-vs-healthy",
        "n": None,
        "study_design": "cross-sectional",
        "citation_key": "stanley-2022",
        "citation_url": "https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.1044743/full",
        "citation_title": "A novel technology for home monitoring of lupus nephritis that tracks the pathogenic urine biomarker ALCAM",
        "citation_year": 2022,
        "citation_venue": "Frontiers in Immunology",
        "direction": "positive",
    },
    {
        "marker": "Siglec-1",
        "aliases": ["CD169", "SIGLEC1"],
        "marker_class": "ifn-pathway",
        "sample_type": "whole-blood",
        "reference_assay": "flow cytometry",
        "effect_metric": "qualitative",
        "effect_value": "monocyte CD169 tracks IFN-alpha activity; same-day responsive to disease-activity changes (pediatric SLE)",
        "comparator": "SLEDAI",
        "n": None,
        "study_design": "longitudinal-cohort",
        "citation_key": "vonstuckrad-2020",
        "citation_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7684796/",
        "citation_title": "SIGLEC1 (CD169) is a sensitive biomarker for the deterioration of the clinical course in childhood systemic lupus erythematosus",
        "citation_year": 2020,
        "citation_venue": "Lupus",
        "direction": "positive",
    },
]


def main() -> int:
    corpus = Corpus(rows=[MarkerRow(**r) for r in SAMPLE_ROWS])
    for r in corpus.rows:
        print(r.model_dump_json())
    print(f"# class counts: {corpus.by_class()}", file=sys.stderr)
    print(f"# sample counts: {corpus.by_sample()}", file=sys.stderr)
    print(f"# distinct markers: {len(corpus.distinct_markers())}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
