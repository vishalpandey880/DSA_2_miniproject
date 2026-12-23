#!/usr/bin/env python3
"""
Generates a clean architecture diagram showing the 4-member code split.
"""

import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib_cache")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "screenshots" / "07_system_architecture.png"


def main() -> None:
    fig, ax = plt.subplots(figsize=(10.6, 5.4), dpi=200)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 10.6)
    ax.set_ylim(0, 5.6)
    ax.axis("off")

    ax.text(
        5.3, 5.18,
        "PulsePoll — Simple 4-Member Code Structure",
        ha="center", va="center", fontsize=15, fontweight="bold", color="#0F172A"
    )
    ax.text(
        5.3, 4.82,
        "One separate file per team member  •  Joined together in src/main.cpp  •  Vishal Pandey (150096725178)",
        ha="center", va="center", fontsize=9.2, color="#475569"
    )

    def card(x, y, w, h, title, lines, fc, ec, hh=0.38):
        ax.add_patch(FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.14",
            facecolor=fc, edgecolor=ec, linewidth=1.8
        ))
        ax.add_patch(FancyBboxPatch(
            (x, y + h - hh), w, hh, boxstyle="round,pad=0.04,rounding_size=0.14",
            facecolor=ec, edgecolor=ec, linewidth=1.0
        ))
        ax.text(x + w / 2, y + h - hh / 2, title,
                ha="center", va="center", fontsize=9.2, fontweight="bold", color="#FFFFFF")
        top = y + h - hh - 0.08
        bot = y + 0.08
        step = min(0.24, (top - bot) / max(len(lines), 1))
        yc = (top + bot) / 2 + step * (len(lines) - 1) / 2
        for ln in lines:
            ax.text(x + w / 2, yc, ln, ha="center", va="center", fontsize=8.2, color="#1E293B")
            yc -= step

    def arrow(x1, y1, x2, y2, col):
        ax.add_patch(FancyArrowPatch(
            (x1, y1), (x2, y2), arrowstyle="-|>,head_length=6,head_width=3.8",
            color=col, linewidth=1.7
        ))

    # Left: Input stream
    card(0.25, 1.75, 2.0, 1.5, "Survey Input",
         ["Live responses", "e.g. 5, 3, 8, 3, 9, 6, 3", "Menu Options 0–9"],
         "#F1F5F9", "#1E3A8A")

    # Middle: 4 team member files
    card(3.1, 3.55, 4.15, 0.98, "Member 1  •  src/partA_median.h",
         ["RunningMedian: MaxHeap + MinHeap", "Insert O(log n)   |   Median O(1)"],
         "#EFF6FF", "#2563EB", hh=0.33)
    card(3.1, 2.40, 4.15, 0.98, "Member 2  •  src/partB_mode.h",
         ["ModeTracker: Custom Hash Table (101 buckets)", "Update O(1) avg   |   Mode O(1)"],
         "#F5F3FF", "#7C3AED", hh=0.33)
    card(3.1, 1.25, 4.15, 0.98, "Member 3  •  src/partC_rank.h",
         ["RankBST: BST with leftSize (equal go right)", "count <= x & k-th smallest: O(h)"],
         "#ECFDF5", "#059669", hh=0.33)
    card(3.1, 0.10, 4.15, 0.98, "Member 4  •  src/partD_range.h",
         ["RangeReport: count[0..10] + prefix[0..10]", "Insert O(1)   |   Range [a, b]: O(1)"],
         "#FFFBEB", "#D97706", hh=0.33)

    # Right: Integration
    card(8.05, 1.65, 2.3, 1.7, "Integration\nsrc/main.cpp",
         ["Joins all 4 headers", "Shows live answers", "Handles bad inputs"],
         "#F8FAFC", "#0F172A", hh=0.52)

    for cy, col in [(4.04, "#2563EB"), (2.89, "#7C3AED"), (1.74, "#059669"), (0.59, "#D97706")]:
        arrow(2.30, 2.50, 3.05, cy, col)
        arrow(7.30, cy, 8.00, 2.50, col)

    plt.tight_layout()
    plt.savefig(OUT, dpi=200, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)
    print(f"Saved {OUT.name}")


if __name__ == "__main__":
    main()
