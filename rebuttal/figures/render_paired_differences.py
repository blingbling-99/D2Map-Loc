"""Redraw supplied aggregate statistics; do not rerun evaluation or bootstrap.

The indoor values are read directly from the deposited statistical CSV. Cambridge
values retain the earlier author-reported summary and are not part of that run.
"""

import csv
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


OUT = Path(__file__).resolve().parent
REBUTTAL = OUT.parent
INDOOR_SOURCE = REBUTTAL / "sources/qualified_pool_20261209/PAIRED_COMPARISONS.csv"
CAMBRIDGE_SOURCE = REBUTTAL / "summaries/paired_results.csv"
BLUE = "#285f79"
GRAY = "#5d6771"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.titlesize": 14,
        "axes.labelsize": 11,
        "xtick.labelsize": 10,
        "ytick.labelsize": 11,
        "svg.fonttype": "none",
        "svg.hashsalt": "d2map-uploaded-statistics-20261209",
    }
)


def read_indoor():
    """Select one prespecified endpoint and block size; retain full precision."""
    with INDOOR_SOURCE.open(newline="", encoding="utf-8") as stream:
        rows = [
            row
            for row in csv.DictReader(stream)
            if row["pool_version"] == "repaired"
            and row["scope"] == "micro"
            and row["block_frames"] == "50"
            and row["metric"] == "r1_pct"
        ]
    assert len(rows) == 8, "Expected the eight supplied repaired-pool comparisons"
    keyed = {}
    for row in rows:
        key = (row["left"], row["right"])
        assert key not in keyed, f"Duplicate comparison: {key}"
        assert row["unit"] == "percentage points"
        assert row["official_queries"] == "17000"
        assert row["draws"] == row["finite_draws"] == "10000"
        keyed[key] = tuple(float(row[field]) for field in ("estimate", "ci_low", "ci_high"))
    return keyed


indoor = read_indoor()


def indoor_row(label, left, right):
    return (label, *indoor[(left, right)])


MAIN_INDOOR = [
    indoor_row("10k vs k-means++10k", "infogs_dd10k", "kmeanspp10k"),
    indoor_row("10k vs Lloyd10k", "infogs_dd10k", "KMeansPP-Lloyd-Representative10k"),
    indoor_row("10k vs Random10k", "infogs_dd10k", "random10k"),
    indoor_row("10k vs Full20k", "infogs_dd10k", "full20k"),
    indoor_row("5k vs k-means++5k", "infogs_dd5k", "kmeanspp5k"),
    indoor_row("5k vs Random5k", "infogs_dd5k", "random5k"),
]
COMPONENTS = [
    indoor_row("NoNorm10k\n(no row normalization)", "infogs_dd10k", "nonorm_dd10k"),
    indoor_row("OneShot10k\n(no iterative update)", "infogs_dd10k", "oneshot_dd10k"),
]

with CAMBRIDGE_SOURCE.open(newline="", encoding="utf-8") as stream:
    cambridge = {row["comparison_id"]: row for row in csv.DictReader(stream)}

CAMBRIDGE = []
for key, label in [
    ("cambridge_10k_d2_vs_seed_own", "Seeding · own valid"),
    ("cambridge_10k_d2_vs_lloyd_own", "Lloyd · own valid"),
    ("cambridge_10k_d2_vs_seed_common", "Seeding · common valid"),
    ("cambridge_10k_d2_vs_lloyd_common", "Lloyd · common valid"),
]:
    row = cambridge[key]
    assert row["dataset"] == "Cambridge" and row["unit"] == "cm"
    CAMBRIDGE.append((label, *(float(row[field]) for field in ("estimate", "ci_lower", "ci_upper"))))


def interval_panel(ax, rows, positions=None):
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#e6e9ed", linewidth=0.8)
    ax.axvline(0, color="#71808b", linestyle=(0, (4, 3)), linewidth=1.2, zorder=1)
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color("#cbd2d9")
    ax.tick_params(axis="y", length=0, pad=12)
    ax.tick_params(axis="x", length=4, color="#a6b0b8")
    positions = positions or list(range(len(rows), 0, -1))
    ax.set_yticks(positions, [row[0] for row in rows])
    ax.set_ylim(0.45, max(positions) + 0.70)
    for y, (label, estimate, low, high) in zip(positions, rows):
        assert low <= estimate <= high
        ax.errorbar(
            estimate,
            y,
            xerr=[[estimate - low], [high - estimate]],
            fmt="o",
            color=BLUE,
            ecolor=BLUE,
            markerfacecolor="white" if "common" in label else BLUE,
            markeredgewidth=1.7,
            markersize=7.0,
            capsize=4.0,
            capthick=1.4,
            elinewidth=1.8,
            zorder=3,
        )
        ax.text(
            estimate,
            y - 0.25,
            f"{estimate:+.3f} [{low:+.3f}, {high:+.3f}]",
            ha="center",
            va="top",
            fontsize=9.5,
            color="#343e47",
            bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.6},
            zorder=4,
        )


def save_figure(fig, name):
    fig.savefig(
        OUT / f"{name}.svg",
        format="svg",
        metadata={
            "Date": "2026-12-09",
            "Creator": "Matplotlib; supplied aggregate statistical files redrawn",
            "Description": "No per-query evaluation or bootstrap recomputation performed by this script.",
        },
    )
    # PNG is generated for local visual inspection; the evidence page embeds SVG.
    fig.savefig(OUT / f"{name}.png", format="png", dpi=150)
    plt.close(fig)


fig, axes = plt.subplots(1, 2, figsize=(18, 9.4))
fig.subplots_adjust(left=0.15, right=0.985, bottom=0.31, top=0.80, wspace=0.50)
fig.patch.set_facecolor("white")
fig.suptitle(
    "D²Map-Loc: paired differences after the indoor candidate repair",
    x=0.055, y=0.96, ha="left", fontsize=20, fontweight="bold", color="#1f2933",
)
fig.text(
    0.055, 0.913,
    "Updated 9 December 2026 · Indoor estimates from uploaded statistical files; Cambridge retains the earlier aggregate summary",
    fontsize=10.5, color=GRAY,
)

interval_panel(axes[0], MAIN_INDOOR, [6.5, 5.5, 4.5, 3.5, 2, 1])
interval_panel(axes[1], CAMBRIDGE)
axes[0].set_xlim(-4.2, 3.2)
axes[0].xaxis.set_major_locator(MultipleLocator(1))
axes[0].set_title("7-Scenes · repaired-pool strict recall", loc="left", pad=31, fontweight="bold")
axes[0].text(
    0, 1.035, "17,000 official queries per arm; query-micro aggregation",
    transform=axes[0].transAxes, fontsize=10, color=GRAY,
)
axes[0].set_xlabel(
    "D² − comparator in R@1 cm/1° (percentage points)\nHigher values favor D²", labelpad=12,
)
axes[1].set_xlim(-0.37, 0.09)
axes[1].xaxis.set_major_locator(MultipleLocator(0.1))
axes[1].set_title("Cambridge · median translation error", loc="left", pad=31, fontweight="bold")
axes[1].text(
    0, 1.035, "Earlier repaired four-scene follow-up; 10k landmarks",
    transform=axes[1].transAxes, fontsize=10, color=GRAY,
)
axes[1].set_xlabel(
    "D² − comparator in scene-averaged median TE (cm)\nLower values favor D²", labelpad=12,
)

main_notes = [
    "7-Scenes source: uploaded PAIRED_COMPARISONS.csv (repaired · micro · 50-frame blocks · R@1 cm/1°).",
    "Indoor bars: paired 95% intervals from 10,000 shared resamples. Randomized baseline metrics are averaged over three fixed seeds.",
    "Intervals condition on these scenes, maps, seeds and frozen backend. An interval crossing zero does not establish equivalence.",
    "Cambridge: equal scene weights; 5,000 within-scene whole-sequence paired resamples. These values are unchanged in this update.",
    "Cambridge common-valid: 1,128 shared queries; all 1,158 queries remain in recall and failure-rate denominators.",
    "The new 7-Scenes source CSV is deposited; Cambridge retains its earlier author-reported aggregate provenance.",
    "Aggregate redraw only: no per-query records were re-evaluated and no bootstrap intervals were recomputed here.",
]
for y, note in zip((0.207, 0.178, 0.149, 0.120, 0.091, 0.062, 0.033), main_notes):
    fig.text(0.055, y, note, ha="left", va="center", fontsize=9.5, color=GRAY)
save_figure(fig, "paired_differences")

fig, ax = plt.subplots(figsize=(12.8, 6.5))
fig.subplots_adjust(left=0.24, right=0.965, bottom=0.39, top=0.77)
fig.patch.set_facecolor("white")
fig.suptitle(
    "7-Scenes: component ablations after candidate repair",
    x=0.055, y=0.955, ha="left", fontsize=18, fontweight="bold", color="#1f2933",
)
fig.text(
    0.055, 0.89,
    "Updated 9 December 2026 · D²10k minus each ablation on the same repaired pools and all 17,000 queries",
    fontsize=10, color=GRAY,
)
interval_panel(ax, COMPONENTS)
ax.set_xlim(-0.5, 11.5)
ax.xaxis.set_major_locator(MultipleLocator(2))
ax.set_xlabel(
    "D²10k − ablation in R@1 cm/1° (percentage points)\nHigher values favor D²10k", labelpad=12,
)
component_notes = [
    "Source: uploaded PAIRED_COMPARISONS.csv (repaired; query-micro; R@1 cm/1°; 50-frame blocks).",
    "Bars: paired 95% intervals from 10,000 shared resamples, conditional on these scenes, maps and frozen backend.",
    "The comparisons support row normalization and iterative updating in this evaluated setting.",
    "They do not establish superiority over k-means++ or Lloyd, or isolate a zero-descriptor effect.",
    "Aggregates redrawn from uploaded statistics; per-query evaluation and bootstrap were not rerun here.",
]
for y, note in zip((0.245, 0.195, 0.145, 0.095, 0.045), component_notes):
    fig.text(0.055, y, note, ha="left", va="center", fontsize=9.5, color=GRAY)
save_figure(fig, "qualified_component_ablations")

print(json.dumps({"main_indoor": MAIN_INDOOR, "cambridge": CAMBRIDGE, "components": COMPONENTS}, indent=2))
for stem in ("paired_differences", "qualified_component_ablations"):
    print(OUT / f"{stem}.svg")
    print(OUT / f"{stem}.png")
