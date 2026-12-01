```python
import os
import math
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY

# ==============================================================================
# CONFIGURATION & COLOR PALETTE
# ==============================================================================
OUTPUT_PDF = "Citadel_Case_Study_CO1.pdf"
CHART_DIR = "citadel_charts_tmp"
os.makedirs(CHART_DIR, exist_ok=True)

NAVY = "#0F2537"
SLATE = "#2C4A63"
TEAL = "#1B7F79"
GOLD = "#C59B27"
CORAL = "#C84B31"
LIGHT_BG = "#F4F7FA"
MID_GRAY = "#64748B"
DARK_TEXT = "#1E293B"
BORDER_GRAY = "#CBD5E1"

plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = BORDER_GRAY
plt.rcParams["axes.linewidth"] = 0.8


# ==============================================================================
# 10 SOPHISTICATED CHARTS (MATPLOTLIB)
# ==============================================================================

def make_chart_1_functions_wheel(path):
    """1. Management Functions Wheel"""
    fig, ax = plt.subplots(figsize=(7.2, 4.1), dpi=300)
    ax.set_aspect("equal")
    ax.axis("off")

    functions = [
        ("PLANNING", "Capital allocation (~$78B),\nprofit returns & macro positioning", 90, 180, NAVY),
        ("ORGANISING", "5 multi-strategy pods,\nspecialist risk & quant teams", 0, 90, TEAL),
        ("LEADING", "Idea meritocracy, high-conviction\noffense & PM mentorship", 270, 360, GOLD),
        ("CONTROLLING", "Real-time Risk Center limits,\ndrawdown stops & stress tests", 180, 270, CORAL),
    ]

    for title, desc, start_deg, end_deg, col in functions:
        wedge = patches.Wedge(
            (0, 0), 1.0, start_deg, end_deg, width=0.46,
            facecolor=col, edgecolor="white", linewidth=2.5, alpha=0.92
        )
        ax.add_patch(wedge)
        mid_rad = math.radians((start_deg + end_deg) / 2.0)
        rx = 0.77 * math.cos(mid_rad)
        ry = 0.77 * math.sin(mid_rad)
        ax.text(
            rx, ry + 0.06, title, ha="center", va="center",
            color="white", fontsize=8.5, fontweight="bold"
        )
        ax.text(
            rx, ry - 0.11, desc, ha="center", va="center",
            color="white", fontsize=6.4, linespacing=1.25
        )

    center_circle = patches.Circle((0, 0), 0.48, facecolor="white", edgecolor=NAVY, linewidth=2)
    ax.add_patch(center_circle)
    ax.text(0, 0.06, "CITADEL", ha="center", va="center", color=NAVY, fontsize=10, fontweight="bold")
    ax.text(0, -0.10, "Integrated Mgmt\nCycle (CO1)", ha="center", va="center", color=SLATE, fontsize=7.2)

    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.12, 1.12)
    plt.title("Chart 1: Citadel Four Management Functions Wheel", fontsize=10.2, fontweight="bold", color=NAVY, pad=4)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_2_evidence_matrix(path):
    """2. Four-Function Evidence Matrix (Strategic Impact vs. Operational Rigor)"""
    fig, ax = plt.subplots(figsize=(7.2, 3.7), dpi=300)
    items = [
        ("Planning", 8.8, 8.5, "Capital discipline & ~$3.5B profit return", NAVY),
        ("Organising", 8.5, 9.2, "Multi-strategy pods + specialist Risk Center", TEAL),
        ("Leading", 9.4, 7.9, "Meritocratic idea flow & 40-hr Situational Awareness execution", GOLD),
        ("Controlling", 8.6, 9.7, "Automated stress-testing & strict pod risk limits", CORAL),
    ]

    ax.axvspan(5, 10.5, ymin=0.5, ymax=1.0, color="#E8F4F8", alpha=0.55)
    ax.axhline(7.5, color=BORDER_GRAY, linestyle="--", linewidth=0.9)
    ax.axvline(7.5, color=BORDER_GRAY, linestyle="--", linewidth=0.9)

    for label, x, y, note, col in items:
        ax.scatter(x, y, s=240, color=col, e
