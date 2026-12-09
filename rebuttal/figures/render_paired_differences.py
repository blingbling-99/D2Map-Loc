"""Redraw author-reported aggregate estimates; this does not rerun experiments."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator


OUT = Path(__file__).resolve().parent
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
        "svg.hashsalt": "d2map-author-reported-20261209",
    }
)

fig, axes = plt.subplots(1, 2, figsize=(16, 7.2))
fig.subplots_adjust(left=0.14, right=0.985, bottom=0.31, top=0.78, wspace=0.52)
fig.patch.set_facecolor("white")
fig.suptitle(
    "D²Map-Loc: reported paired differences",
    x=0.065,
    y=0.955,
    ha="left",
    fontsize=19,
    fontweight="bold",
    color="#1f2933",
)
fig.text(
    0.065,
    0.901,
    "Snapshot: 9 December 2026  ·  Points and intervals transcribed from author-reported summaries",
    fontsize=10.5,
    color=GRAY,
)

left = [
    ("10k vs seeding", -0.139, -0.722, 0.441),
    ("5k vs seeding", -0.010, -1.094, 1.092),
]
right = [
    ("Seeding · own valid", -0.178, -0.324, -0.065),
    ("Lloyd · own valid", -0.118, -0.268, 0.023),
    ("Seeding · common valid", -0.165, -0.327, -0.045),
    ("Lloyd · common valid", -0.106, -0.262, 0.035),
]

for ax, rows in zip(axes, (left, right)):
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#e6e9ed", linewidth=0.8)
    ax.axvline(0, color="#71808b", linestyle=(0, (4, 3)), linewidth=1.2, zorder=1)
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color("#cbd2d9")
    ax.tick_params(axis="y", length=0, pad=12)
    ax.tick_params(axis="x", length=4, color="#a6b0b8")
    positions = list(range(len(rows), 0, -1))
    ax.set_yticks(positions, [r[0] for r in rows])
    ax.set_ylim(0.45, len(rows) + 0.70)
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

axes[0].set_xlim(-1.5, 1.5)
axes[0].xaxis.set_major_locator(MultipleLocator(0.5))
axes[0].set_title("7-Scenes · strict recall", loc="left", pad=31, fontweight="bold")
axes[0].text(
    0,
    1.035,
    "Qualified-pool run complete (author-reported)",
    transform=axes[0].transAxes,
    fontsize=10,
    color=GRAY,
)
axes[0].set_xlabel(
    "D² − comparator in R@1 cm/1° (percentage points)\nHigher values favor D²",
    labelpad=12,
)

axes[1].set_xlim(-0.37, 0.09)
axes[1].xaxis.set_major_locator(MultipleLocator(0.1))
axes[1].set_title("Cambridge · median translation error", loc="left", pad=31, fontweight="bold")
axes[1].text(
    0,
    1.035,
    "Repaired four-scene follow-up; 10k landmarks",
    transform=axes[1].transAxes,
    fontsize=10,
    color=GRAY,
)
axes[1].set_xlabel(
    "D² − comparator in scene-averaged median TE (cm)\nLower values favor D²",
    labelpad=12,
)

notes = [
    "Bars: reported paired 95% intervals. Baseline metrics are computed per seed, then averaged over three fixed seeds.",
    "7-Scenes: 17,000 queries per budget. Remaining qualified-pool comparison values have not yet been supplied.",
    "Cambridge: equal scene weights and whole-sequence resampling; its four-scene results are unchanged in this update.",
    "Cambridge common-valid: 1,128 shared queries. All 1,158 queries remain in recall and failure-rate denominators.",
    "Author-reported aggregates redrawn. Original raw artifacts are not deposited; no experiments or bootstrap intervals were recomputed here.",
]
for y, note in zip((0.180, 0.145, 0.110, 0.075, 0.040), notes):
    fig.text(0.065, y, note, ha="left", va="center", fontsize=9.5, color=GRAY)

fig.savefig(
    OUT / "paired_differences.svg",
    format="svg",
    metadata={"Date": "2026-12-09", "Creator": "Matplotlib; author-reported aggregate summary redraw"},
)
fig.savefig(OUT / "paired_differences.png", format="png", dpi=180)
plt.close(fig)
print(OUT / "paired_differences.svg")
print(OUT / "paired_differences.png")

