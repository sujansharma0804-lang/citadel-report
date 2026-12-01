import io
import math
import os
import tempfile
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap
import streamlit as st

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT

# ==============================================================================
# COLOR PALETTE & MATPLOTLIB SETTINGS
# ==============================================================================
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
    fig, ax = plt.subplots(figsize=(7.4, 4.0), dpi=300)
    ax.set_aspect("equal")
    ax.axis("off")

    functions = [
        ("PLANNING", "~$78B capital &\n~$3.5B profit return", 95, 175, NAVY),
        ("ORGANISING", "5 strategy pods &\ncentral quant/risk", 5, 85, TEAL),
        ("LEADING", "Idea meritocracy &\nfast book execution", 275, 355, GOLD),
        ("CONTROLLING", "Real-time Risk Center\n& drawdown limits", 185, 265, CORAL),
    ]

    for title, desc, start_deg, end_deg, col in functions:
        wedge = patches.Wedge(
            (0, 0), 1.05, start_deg, end_deg, width=0.52,
            facecolor=col, edgecolor="white", linewidth=2.5, alpha=0.94
        )
        ax.add_patch(wedge)
        mid_rad = math.radians((start_deg + end_deg) / 2.0)
        rx = 0.78 * math.cos(mid_rad)
        ry = 0.78 * math.sin(mid_rad)
        ax.text(rx, ry + 0.06, title, ha="center", va="center", color="white", fontsize=8.0, fontweight="bold")
        ax.text(rx, ry - 0.09, desc, ha="center", va="center", color="white", fontsize=6.0, linespacing=1.2)

    center_circle = patches.Circle((0, 0), 0.51, facecolor="white", edgecolor=NAVY, linewidth=2)
    ax.add_patch(center_circle)
    ax.text(0, 0.07, "CITADEL", ha="center", va="center", color=NAVY, fontsize=10, fontweight="bold")
    ax.text(0, -0.09, "4 Functions\n(CO1)", ha="center", va="center", color=SLATE, fontsize=7.2)

    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-1.15, 1.15)
    plt.title("Chart 1: Citadel Four Management Functions Wheel", fontsize=10, fontweight="bold", color=NAVY, pad=4)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_2_evidence_matrix(path):
    fig, ax = plt.subplots(figsize=(7.4, 3.6), dpi=300)
    items = [
        ("Planning", 8.8, 8.5, "Capital discipline & ~$3.5B return", NAVY, (0, 12), (0, -16)),
        ("Organising", 8.4, 9.2, "5 pods + specialist Risk Center", TEAL, (0, 12), (0, -16)),
        ("Leading", 9.5, 7.9, "Meritocracy & ~40-hr book deal", GOLD, (0, 12), (-10, -16)),
        ("Controlling", 8.5, 9.7, "Stress tests & pod drawdown stops", CORAL, (0, 12), (0, -16)),
    ]

    ax.axvspan(7.5, 10.4, ymin=0.45, ymax=1.0, color="#E8F4F8", alpha=0.55)
    ax.axhline(7.5, color=BORDER_GRAY, linestyle="--", linewidth=0.9)
    ax.axvline(7.5, color=BORDER_GRAY, linestyle="--", linewidth=0.9)

    for label, x, y, note, col, up_off, dn_off in items:
        ax.scatter(x, y, s=220, color=col, edgecolors="white", linewidth=1.6, zorder=4)
        ax.annotate(label, (x, y), xytext=up_off, textcoords="offset points",
                    ha="center", va="bottom", fontsize=8.2, fontweight="bold", color=col)
        ax.annotate(note, (x, y), xytext=dn_off, textcoords="offset points",
                    ha="center", va="top", fontsize=6.3, color=DARK_TEXT)

    ax.set_xlim(6.0, 10.4)
    ax.set_ylim(6.6, 10.4)
    ax.set_xlabel("Strategic & Capital Impact Score (1-10)", fontsize=8.2, fontweight="bold", color=NAVY)
    ax.set_ylabel("Operational & Control Rigor Score (1-10)", fontsize=8.2, fontweight="bold", color=NAVY)
    ax.set_title("Chart 2: Four-Function Evidence Matrix (Citadel Case)", fontsize=10, fontweight="bold", color=NAVY, pad=6)
    ax.grid(True, linestyle=":", alpha=0.45)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_3_mintzberg_radar(path):
    roles = [
        "Figurehead", "Leader", "Liaison", "Monitor",
        "Disseminator", "Spokesperson", "Entrepreneur",
        "Disturbance\nHandler", "Resource\nAllocator", "Negotiator"
    ]
    scores = [7.5, 9.2, 8.0, 9.5, 7.8, 7.2, 9.0, 9.6, 9.4, 8.3]

    n_roles = len(roles)
    angles = np.linspace(0, 2 * np.pi, n_roles, endpoint=False).tolist()
    scores_loop = scores + scores[:1]
    angles_loop = angles + angles[:1]

    fig, ax = plt.subplots(figsize=(6.8, 3.8), dpi=300, subplot_kw=dict(polar=True))
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)

    ax.plot(angles_loop, scores_loop, color=TEAL, linewidth=2.2)
    ax.fill(angles_loop, scores_loop, color=TEAL, alpha=0.25)

    ax.set_xticks(angles)
    ax.set_xticklabels(roles, fontsize=7.0, fontweight="bold", color=DARK_TEXT)
    ax.set_ylim(0, 10)
    ax.set_yticks([2, 4, 6, 8, 10])
    ax.set_yticklabels(["2", "4", "6", "8", "10"], fontsize=6.5, color=MID_GRAY)
    ax.set_title("Chart 3: Mintzberg Managerial Roles Radar (Ken Griffin)", fontsize=10, fontweight="bold", color=NAVY, pad=12)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_4_mintzberg_clusters(path):
    fig, ax = plt.subplots(figsize=(7.4, 3.4), dpi=300)
    clusters = [
        ("Interpersonal\n(Avg: 8.3/10)", ["Figurehead", "Leader", "Liaison"], NAVY),
        ("Informational\n(Avg: 8.2/10)", ["Monitor", "Disseminator", "Spokesperson"], TEAL),
        ("Decisional\n(Avg: 9.1/10)", ["Entrepreneur", "Disturbance Handler", "Resource Allocator", "Negotiator"], GOLD),
    ]

    x_positions = [1.8, 5.0, 8.2]
    for (cname, rlist, col), x0 in zip(clusters, x_positions):
        box = patches.FancyBboxPatch(
            (x0 - 1.38, 0.8), 2.76, 5.4,
            boxstyle="round,pad=0.12,rounding_size=0.22",
            facecolor=col, edgecolor="none", alpha=0.12
        )
        ax.add_patch(box)
        header = patches.FancyBboxPatch(
            (x0 - 1.38, 5.25), 2.76, 0.95,
            boxstyle="round,pad=0.06,rounding_size=0.16",
            facecolor=col, edgecolor="none", alpha=0.92
        )
        ax.add_patch(header)
        ax.text(x0, 5.72, cname, ha="center", va="center", color="white", fontsize=7.6, fontweight="bold")

        y_cursor = 4.65
        for r in rlist:
            ax.text(x0, y_cursor, f"- {r}", ha="center", va="center", color=DARK_TEXT, fontsize=7.4, fontweight="bold")
            y_cursor -= 0.82

    ax.set_xlim(0, 10)
    ax.set_ylim(0.5, 6.6)
    ax.axis("off")
    plt.title("Chart 4: Mintzberg Role Clusters & Observed Emphasis", fontsize=10, fontweight="bold", color=NAVY, pad=4)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_5_katz_triangle(path):
    fig, ax = plt.subplots(figsize=(7.2, 3.6), dpi=300)
    ax.set_aspect("equal")
    ax.axis("off")

    top = (5.0, 6.1)
    bl = (1.4, 1.0)
    br = (8.6, 1.0)
    tri = patches.Polygon([top, bl, br], closed=True, facecolor="#F8FAFC", edgecolor=NAVY, linewidth=2)
    ax.add_patch(tri)

    circles = [
        (5.0, 4.45, 1.12, NAVY, "CONCEPTUAL (38%)", "Cross-asset synthesis\n& capital discipline"),
        (3.3, 2.05, 0.94, TEAL, "TECHNICAL (34%)", "Quant signals, liquidity\n& risk analytics"),
        (6.7, 2.05, 0.84, GOLD, "HUMAN (28%)", "Pod talent alignment &\npressure coaching"),
    ]
    for cx, cy, rad, col, title, sub in circles:
        c = patches.Circle((cx, cy), rad, facecolor=col, edgecolor="white", linewidth=2, alpha=0.92)
        ax.add_patch(c)
        ax.text(cx, cy + 0.14, title, ha="center", va="center", color="white", fontsize=6.8, fontweight="bold")
        ax.text(cx, cy - 0.24, sub, ha="center", va="center", color="white", fontsize=5.5, linespacing=1.2)

    ax.set_xlim(0.5, 9.5)
    ax.set_ylim(0.4, 6.7)
    plt.title("Chart 5: Katz Managerial Skills Triangle (Senior Leadership)", fontsize=10, fontweight="bold", color=NAVY, pad=4)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_6_approach_timeline(path):
    fig, ax = plt.subplots(figsize=(7.4, 3.2), dpi=300)
    milestones = [
        (1990, "1990: Quant Core", "Systematic roots &\nrisk discipline", NAVY),
        (2006, "2006: Scale & Crisis", "Distressed books &\nmulti-strategy growth", TEAL),
        (2016, "2016: Pod & Risk Tech", "Pod autonomy &\ncentral risk engine", GOLD),
        (2026, "2026: Adaptive Leader", "~$78B capital, ~$3.5B\nprofit return & agility", CORAL),
    ]

    ax.plot([1990, 2026], [0, 0], color=SLATE, linewidth=2.5, zorder=2)
    for yr, heading, desc, col in milestones:
        ax.scatter(yr, 0, s=170, color=col, edgecolor="white", linewidth=2, zorder=4)
        offset = 0.52 if yr in (1990, 2016) else -0.62
        va_align = "bottom" if offset > 0 else "top"
        ax.text(yr, offset, f"{heading}\n{desc}", ha="center", va=va_align, fontsize=6.6, color=DARK_TEXT, fontweight="bold")

    ax.set_xlim(1984, 2032)
    ax.set_ylim(-1.45, 1.35)
    ax.axis("off")
    plt.title("Chart 6: Evolution of Citadel's Management Approach (1990-2026)", fontsize=10, fontweight="bold", color=NAVY, pad=4)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_7_theory_heatmap(path):
    theories = [
        "Systems Theory",
        "Contingency Theory",
        "Learning Organisation",
        "Classical / Bureaucratic",
        "Behavioural / HR"
    ]
    dimensions = [
        "Pod Autonomy",
        "Central Risk Control",
        "Volatility Adaptation",
        "Quant/Tech Scaling",
        "Talent Meritocracy"
    ]
    matrix = np.array([
        [9.2, 9.6, 8.8, 9.5, 8.0],
        [9.0, 8.7, 9.7, 8.2, 7.8],
        [8.5, 7.6, 9.1, 9.3, 9.2],
        [4.5, 8.5, 4.0, 6.8, 4.2],
        [7.8, 6.2, 7.5, 7.0, 9.0],
    ])

    cmap = LinearSegmentedColormap.from_list("citadel_hm", ["#E2E8F0", "#68B0AB", "#0F2537"])
    fig, ax = plt.subplots(figsize=(7.4, 3.5), dpi=300)
    im = ax.imshow(matrix, cmap=cmap, aspect="auto", vmin=3, vmax=10)

    ax.set_xticks(np.arange(len(dimensions)))
    ax.set_yticks(np.arange(len(theories)))
    ax.set_xticklabels(dimensions, fontsize=7.3, fontweight="bold", color=DARK_TEXT, rotation=12, ha="right")
    ax.set_yticklabels(theories, fontsize=7.3, fontweight="bold", color=DARK_TEXT)

    for i in range(len(theories)):
        for j in range(len(dimensions)):
            val = matrix[i, j]
            txt_col = "white" if val >= 7.5 else DARK_TEXT
            ax.text(j, i, f"{val:.1f}", ha="center", va="center", color=txt_col, fontsize=7.3, fontweight="bold")

    cbar = plt.colorbar(im, ax=ax, fraction=0.035, pad=0.03)
    cbar.ax.tick_params(labelsize=6.5)
    cbar.set_label("Fit Score (1-10)", fontsize=7.3, fontweight="bold", color=NAVY)
    ax.set_title("Chart 7: Management Theory-Fit Heat Map for Citadel", fontsize=10, fontweight="bold", color=NAVY, pad=6)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_8_swot(path):
    fig, ax = plt.subplots(figsize=(7.4, 3.6), dpi=300)
    ax.axis("off")

    quads = [
        (0.02, 0.53, 0.46, 0.43, "#E6F4F1", TEAL, "STRENGTHS (Internal)",
         "- ~$78B capital & top multi-strategy track record\n- Real-time centralized risk & quant systems\n- ~280 PhDs & high-conviction execution speed"),
        (0.52, 0.53, 0.46, 0.43, "#FEF6E4", GOLD, "WEAKNESSES (Internal)",
         "- Key-person / founder concentration risk\n- High compensation & talent retention pressure\n- Pod drawdowns can weigh on net returns"),
        (0.02, 0.03, 0.46, 0.43, "#E8EEF5", NAVY, "OPPORTUNITIES (External)",
         "- Dislocated portfolio & block acquisitions\n- AI/ML alpha & automated risk-analytics scale\n- Global cross-asset & regional expansion"),
        (0.52, 0.03, 0.46, 0.43, "#FDECE8", CORAL, "THREATS (External)",
         "- Crowded multi-manager pod strategies & leverage\n- Sharp commodity, rates, or AI regime shifts\n- Quant talent competition & regulatory scrutiny"),
    ]

    for x, y, w, h, bg, border, title, bullets in quads:
        rect = patches.FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.01,rounding_size=0.02",
            facecolor=bg, edgecolor=border, linewidth=1.5
        )
        ax.add_patch(rect)
        ax.text(x + 0.02, y + h - 0.05, title, ha="left", va="top", fontsize=7.8, fontweight="bold", color=border)
        ax.text(x + 0.02, y + h - 0.13, bullets, ha="left", va="top", fontsize=6.5, color=DARK_TEXT, linespacing=1.3)

    plt.suptitle("Chart 8: Strategic SWOT Quadrant - Citadel", fontsize=10, fontweight="bold", color=NAVY, y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_9_stakeholder_grid(path):
    fig, ax = plt.subplots(figsize=(7.4, 3.5), dpi=300)
    stakeholders = [
        ("Institutional LPs", 9.0, 8.8, NAVY, (0, -13)),
        ("PMs & Quants", 8.2, 9.4, TEAL, (0, -13)),
        ("Risk & Exec Leaders", 9.5, 9.6, GOLD, (-12, -13)),
        ("Regulators", 9.2, 6.5, CORAL, (0, -13)),
        ("Prime Brokers", 7.8, 7.2, SLATE, (0, -13)),
        ("PhD / Talent Pipeline", 4.3, 7.6, "#4A90E2", (0, -13)),
    ]

    ax.axhline(7.5, color=BORDER_GRAY, linestyle="--", linewidth=1)
    ax.axvline(7.0, color=BORDER_GRAY, linestyle="--", linewidth=1)
    ax.text(9.9, 10.0, "MANAGE CLOSELY", ha="right", va="top", fontsize=6.8, fontweight="bold", color=NAVY, alpha=0.65)
    ax.text(3.2, 10.0, "KEEP INFORMED", ha="left", va="top", fontsize=6.8, fontweight="bold", color=SLATE, alpha=0.65)

    for name, interest, power, col, off in stakeholders:
        ax.scatter(interest, power, s=190, color=col, edgecolors="white", linewidth=1.5, zorder=4)
        ax.annotate(name, (interest, power), xytext=off, textcoords="offset points",
                    ha="center", va="top", fontsize=6.8, fontweight="bold", color=DARK_TEXT)

    ax.set_xlim(3.0, 10.2)
    ax.set_ylim(5.6, 10.2)
    ax.set_xlabel("Interest / Engagement Level (1-10)", fontsize=8.2, fontweight="bold", color=NAVY)
    ax.set_ylabel("Influence / Power Level (1-10)", fontsize=8.2, fontweight="bold", color=NAVY)
    ax.set_title("Chart 9: Stakeholder Power-Interest Grid", fontsize=10, fontweight="bold", color=NAVY, pad=6)
    ax.grid(True, linestyle=":", alpha=0.4)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_10_impact_feasibility(path):
    fig, ax = plt.subplots(figsize=(7.4, 3.5), dpi=300)
    options = [
        ("Rec 1 (Selected): Crowding &\nCapital Governor", 9.2, 8.2, TEAL, (-10, -14)),
        ("Rec 2: Cross-Pod Drawdown\nStress-Simulations", 8.4, 8.9, NAVY, (0, -14)),
        ("Rec 3: Succession & Rotation\nTracks", 8.0, 6.8, GOLD, (0, -14)),
        ("Rec 4: Full Algorithmic Pod\nReplacement", 7.2, 3.8, CORAL, (0, -14)),
    ]

    ax.axvline(6.5, color=BORDER_GRAY, linestyle="--", linewidth=1)
    ax.axhline(7.5, color=BORDER_GRAY, linestyle="--", linewidth=1)
    ax.text(9.9, 10.0, "HIGH IMPACT / HIGH FEASIBILITY", ha="right", va="top",
            fontsize=6.8, fontweight="bold", color=TEAL)

    for label, feas, imp, col, off in options:
        ax.scatter(feas, imp, s=210, color=col, edgecolors="white", linewidth=1.5, zorder=4)
        ax.annotate(label, (feas, imp), xytext=off, textcoords="offset points",
                    ha="center", va="top", fontsize=6.6, fontweight="bold", color=DARK_TEXT)

    ax.set_xlim(3.0, 10.2)
    ax.set_ylim(3.0, 10.2)
    ax.set_xlabel("Implementation Feasibility Score (1-10)", fontsize=8.2, fontweight="bold", color=NAVY)
    ax.set_ylabel("Strategic Challenge Impact Score (1-10)", fontsize=8.2, fontweight="bold", color=NAVY)
    ax.set_title("Chart 10: Recommendation Impact-Feasibility Matrix", fontsize=10, fontweight="bold", color=NAVY, pad=6)
    ax.grid(True, linestyle=":", alpha=0.4)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def build_all_charts(chart_dir):
    paths = {
        "c1": os.path.join(chart_dir, "c1_wheel.png"),
        "c2": os.path.join(chart_dir, "c2_evidence.png"),
        "c3": os.path.join(chart_dir, "c3_radar.png"),
        "c4": os.path.join(chart_dir, "c4_clusters.png"),
        "c5": os.path.join(chart_dir, "c5_katz.png"),
        "c6": os.path.join(chart_dir, "c6_timeline.png"),
        "c7": os.path.join(chart_dir, "c7_heatmap.png"),
        "c8": os.path.join(chart_dir, "c8_swot.png"),
        "c9": os.path.join(chart_dir, "c9_stakeholder.png"),
        "c10": os.path.join(chart_dir, "c10_matrix.png"),
    }
    make_chart_1_functions_wheel(paths["c1"])
    make_chart_2_evidence_matrix(paths["c2"])
    make_chart_3_mintzberg_radar(paths["c3"])
    make_chart_4_mintzberg_clusters(paths["c4"])
    make_chart_5_katz_triangle(paths["c5"])
    make_chart_6_approach_timeline(paths["c6"])
    make_chart_7_theory_heatmap(paths["c7"])
    make_chart_8_swot(paths["c8"])
    make_chart_9_stakeholder_grid(paths["c9"])
    make_chart_10_impact_feasibility(paths["c10"])
    return paths


# ==============================================================================
# 10-PAGE PDF REPORT BUILDER (REPORTLAB)
# ==============================================================================
def draw_page_chrome(canvas, doc):
    canvas.saveState()
    page_num = canvas.getPageNumber()
    width, height = A4

    canvas.setStrokeColor(colors.HexColor(BORDER_GRAY))
    canvas.setLineWidth(0.6)
    canvas.line(42, height - 34, width - 42, height - 34)
    canvas.setFont("Helvetica-Bold", 7.8)
    canvas.setFillColor(colors.HexColor(NAVY))
    canvas.drawString(42, height - 26, "PORT A - CASE STUDY ANALYSIS (CO1 | 15 MARKS) | CITADEL")
    canvas.setFont("Helvetica", 7.8)
    canvas.setFillColor(colors.HexColor(MID_GRAY))
    canvas.drawRightString(width - 42, height - 26, "Management Principles & Organisational Practice")

    canvas.line(42, 32, width - 42, 32)
    canvas.setFont("Helvetica", 7.8)
    canvas.setFillColor(colors.HexColor(MID_GRAY))
    canvas.drawString(42, 20, "Sources: Citadel Disclosures, Risk/Talent Architecture & 2025-2026 Financial Press")
    canvas.drawRightString(width - 42, 20, f"Page {page_num} of 10")
    canvas.restoreState()


def generate_pdf_bytes():
    with tempfile.TemporaryDirectory() as tmpdir:
        chart_paths = build_all_charts(tmpdir)
        buffer = io.BytesIO()

        doc = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            leftMargin=42,
            rightMargin=42,
            topMargin=44,
            bottomMargin=42,
        )

        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            "TitleStyle", parent=styles["Heading1"], fontSize=16.5, leading=20.5,
            textColor=colors.HexColor(NAVY), spaceAfter=3
        )
        h1_style = ParagraphStyle(
            "H1Style", parent=styles["Heading2"], fontSize=12.2, leading=15,
            textColor=colors.HexColor(NAVY), spaceBefore=5, spaceAfter=3.5
        )
        h2_style = ParagraphStyle(
            "H2Style", parent=styles["Heading3"], fontSize=10.0, leading=12.5,
            textColor=colors.HexColor(TEAL), spaceBefore=4, spaceAfter=2.5
        )
        body_style = ParagraphStyle(
            "BodyStyle", parent=styles["Normal"], fontSize=8.9, leading=12.4,
            textColor=colors.HexColor(DARK_TEXT), alignment=TA_JUSTIFY, spaceAfter=4
        )
        bullet_style = ParagraphStyle(
            "BulletStyle", parent=body_style, leftIndent=12, firstLineIndent=-8, spaceAfter=2.5
        )
        th_style = ParagraphStyle(
            "THStyle", parent=styles["Normal"], fontName="Helvetica-Bold",
            fontSize=7.8, leading=10.2, textColor=colors.white, alignment=TA_LEFT
        )
        td_style = ParagraphStyle(
            "TDStyle", parent=styles["Normal"], fontName="Helvetica",
            fontSize=7.5, leading=10.0, textColor=colors.HexColor(DARK_TEXT), alignment=TA_LEFT
        )
        td_bold = ParagraphStyle(
            "TDBold", parent=td_style, fontName="Helvetica-Bold", textColor=colors.HexColor(NAVY)
        )

        def img_flow(p, w=6.75 * inch, h=3.45 * inch):
            return Image(p, width=w, height=h)

        def data_table(rows, col_widths):
            formatted = []
            for r_idx, row in enumerate(rows):
                new_row = []
                for c_idx, cell in enumerate(row):
                    if r_idx == 0:
                        new_row.append(Paragraph(str(cell), th_style))
                    elif c_idx == 0:
                        new_row.append(Paragraph(str(cell), td_bold))
                    else:
                        new_row.append(Paragraph(str(cell), td_style))
                formatted.append(new_row)

            t = Table(formatted, colWidths=col_widths, repeatRows=1)
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(NAVY)),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor(LIGHT_BG)]),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor(BORDER_GRAY)),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ]))
            return t

        story = []

        # ==================== PAGE 1 ====================
        story.append(Paragraph("PORT A - CASE STUDY ANALYSIS (CO1, 15 MARKS)", h2_style))
        story.append(Paragraph("Strategic & Managerial Analysis of Citadel", title_style))
        story.append(Paragraph(
            "Evaluating Management Functions, Mintzberg Roles, Katz Skills, Organisational Theory Fit, and Adaptive Risk Governance",
            body_style
        ))
        story.append(HRFlowable(width="100%", thickness=1.2, color=colors.HexColor(GOLD), spaceBefore=3, spaceAfter=6))

        evidence_rows = [
            ["Source Category", "Document / Reference (2025-2026)", "Key Empirical Evidence Used"],
            ["Website & Disclosures", "Citadel Strategy, Risk & Talent Overview", "Five strategies (Commodities, Credit & Convertibles, Equities, Fixed Income & Macro, GQS); Risk Management Center; ~280 PhDs."],
            ["Investor Capital Data", "Citadel Capital & Flagship Reporting (2017-2026)", "~$78B investment capital (Nov 2026); ~$33B returned to clients (2017-2025); strong 2026 flagship rebound after 2025 volatility."],
            ["News Article 1", "Financial Press on Profit Distributions (Late 2026)", "Citadel plans to return ~$3.5B in client profits at year-end 2026 to keep fund capacity disciplined and prevent crowding."],
            ["News Article 2", "Financial Press on Situational Awareness Book (July 2026)", "Citadel rapidly evaluated, acquired, and unwound Situational Awareness's public equities book in roughly 40 hours."],
        ]
        story.append(data_table(evidence_rows, [1.45 * inch, 2.25 * inch, 3.3 * inch]))
        story.append(Spacer(1, 5))

        story.append(Paragraph("Executive Overview", h1_style))
        story.append(Paragraph(
            "Founded in 1990 by Kenneth C. Griffin, Citadel operates as one of the world's leading multi-strategy alternative investment firms. "
            "Because Citadel is a privately held partnership rather than a public company, this analysis draws on official strategy and risk "
            "disclosures, investor capital reporting, and financial press coverage from 2025-2026. Rather than maximising assets under management "
            "at any cost, Citadel pairs autonomous portfolio-manager (PM) pods with centralised real-time risk surveillance, proprietary "
            "quantitative research, and disciplined capital capacity management.",
            body_style
        ))
        story.append(Spacer(1, 3))
        story.append(img_flow(chart_paths["c1"], w=6.7 * inch, h=3.35 * inch))
        story.append(PageBreak())

        # ==================== PAGE 2 ====================
        story.append(Paragraph("1. Four Management Functions & Evidence-Backed Examples", h1_style))
        story.append(Paragraph(
            "Management theory groups core managerial activity into Planning, Organising, Leading, and Controlling. At Citadel, these four "
            "functions work together as a continuous cycle linking capital allocation, pod structure, high-conviction leadership, and "
            "real-time risk governance.",
            body_style
        ))

        story.append(Paragraph("1.1 Planning - Capital Capacity & Profit Distribution Discipline", h2_style))
        story.append(Paragraph(
            "Planning sets strategic targets, capital budgets, and risk guardrails ahead of execution. In multi-strategy investing, excess "
            "capital can dilute returns by pushing trades into crowded positions. Citadel manages capacity proactively: after returning roughly "
            "$33 billion in profits between 2017 and 2025, it planned an additional ~$3.5 billion client profit return in late 2026 alongside "
            "approximately $78 billion in managed capital.",
            body_style
        ))

        story.append(Paragraph("1.2 Organising - Multi-Strategy Pods & Specialist Risk Architecture", h2_style))
        story.append(Paragraph(
            "Organising structures teams, authority lines, and coordination across five core strategies—Commodities, Credit & Convertibles, "
            "Equities, Fixed Income & Macro, and Global Quantitative Strategies (GQS)—backed by shared technology, quantitative research, and "
            "asset-class-specialist risk teams. With over 40% of personnel holding advanced degrees and roughly 280 PhDs across 60+ disciplines, "
            "Citadel combines pod autonomy with centralised infrastructure.",
            body_style
        ))
        story.append(Spacer(1, 3))
        story.append(img_flow(chart_paths["c2"], w=6.7 * inch, h=3.35 * inch))
        story.append(PageBreak())

        # ==================== PAGE 3 ====================
        story.append(Paragraph("1. Four Management Functions (Continued)", h1_style))

        story.append(Paragraph("1.3 Leading - High-Conviction Execution & Meritocratic Idea Flow", h2_style))
        story.append(Paragraph(
            "Leading motivates talent, shapes norms, and guides decisive execution under uncertainty. Citadel fosters an idea meritocracy where "
            "analytical evidence matters more than hierarchy, enabling portfolio managers to size high-conviction trades within defined limits. "
            "During market dislocations, leadership moves swiftly—exemplified in late July 2026 when Citadel evaluated, acquired, and unwound "
            "Situational Awareness's public equities portfolio in roughly 40 hours.",
            body_style
        ))

        story.append(Paragraph("1.4 Controlling - Real-Time Risk Center & Drawdown Governance", h2_style))
        story.append(Paragraph(
            "Controlling tracks live performance against standards and enforces corrective action before small losses escalate. Citadel's Risk "
            "Management Center monitors positions intraday, runs automated stress tests, tracks factor and liquidity exposures, and enforces strict "
            "pod-level drawdown limits to contain tail risks early.",
            body_style
        ))
        story.append(Spacer(1, 5))

        func_table_rows = [
            ["Function", "Core Purpose", "Citadel Evidence (2025-2026)", "Strategic Outcome"],
            ["Planning", "Set targets & allocate capital", "~$78B capital; ~$3.5B profit return planned (late 2026); ~$33B returned (2017-2025)", "Preserves alpha & prevents crowding"],
            ["Organising", "Align teams, pods & systems", "5 strategies + quant/tech + ~280 PhDs & specialist risk teams", "Scalable specialisation & speed"],
            ["Leading", "Align culture & drive action", "Idea meritocracy; ~40-hr execution on July 2026 Situational Awareness book", "Decisive execution under pressure"],
            ["Controlling", "Monitor & enforce limits", "Risk Management Center intraday monitoring, stress tests & drawdown stops", "Early containment of tail drawdowns"],
        ]
        story.append(data_table(func_table_rows, [1.05 * inch, 1.45 * inch, 2.55 * inch, 1.95 * inch]))
        story.append(Spacer(1, 6))
        story.append(Paragraph(
            "Synthesis: Citadel's strength comes from tight synchronisation—Planning sets capacity boundaries, Organising isolates strategy "
            "specialisation, Leading accelerates crisis execution, and Controlling prevents isolated pod drawdowns from harming the firm.",
            body_style
        ))
        story.append(PageBreak())

        # ==================== PAGE 4 ====================
        story.append(Paragraph("2. Mintzberg's Managerial Roles - Founder & CEO Ken Griffin", h1_style))
        story.append(Paragraph(
            "Henry Mintzberg grouped managerial work into ten roles across Interpersonal, Informational, and Decisional clusters. As Founder "
            "and CEO of Citadel, Kenneth C. Griffin demonstrates especially strong engagement in Decisional and Informational roles while "
            "anchoring institutional credibility across global markets.",
            body_style
        ))

        story.append(Paragraph("2.1 Interpersonal Cluster (Figurehead, Leader, Liaison)", h2_style))
        story.append(Paragraph(
            "- Figurehead & Leader: Represents Citadel's institutional standing globally while setting rigorous analytical expectations, "
            "mentoring portfolio managers in risk-adjusted sizing, and reinforcing a culture where strong ideas prevail over seniority.",
            bullet_style
        ))
        story.append(Paragraph(
            "- Liaison: Maintains strong links across global financial centres, institutional allocators, academic research pipelines, and "
            "senior leaders across Citadel's investment and engineering teams.",
            bullet_style
        ))

        story.append(Paragraph("2.2 Informational Cluster (Monitor, Disseminator, Spokesperson)", h2_style))
        story.append(Paragraph(
            "- Monitor: Stays close to market microstructure, cross-asset volatility, and real-time risk telemetry rather than relying "
            "solely on delayed summary reports.",
            bullet_style
        ))
        story.append(Paragraph(
            "- Disseminator & Spokesperson: Communicates risk posture, capital return decisions, and macro views to internal investment "
            "teams as well as institutional investors and external forums.",
            bullet_style
        ))
        story.append(Spacer(1, 3))
        story.append(img_flow(chart_paths["c3"], w=6.5 * inch, h=3.55 * inch))
        story.append(PageBreak())

        # ==================== PAGE 5 ====================
        story.append(Paragraph("2. Mintzberg Clusters & Katz's Managerial Skills", h1_style))

        story.append(Paragraph("2.3 Decisional Cluster (Entrepreneur, Disturbance Handler, Resource Allocator, Negotiator)", h2_style))
        story.append(Paragraph(
            "Decisional roles sit at the centre of Citadel's model. As Entrepreneur, leadership spots asymmetric opportunities and scales "
            "quantitative and fundamental capabilities; as Disturbance Handler, it responds swiftly to dislocations and forced liquidations "
            "(seen in the July 2026 Situational Awareness equities book deal); as Resource Allocator, it directs capital and risk limits "
            "across pods; and as Negotiator, it structures complex block transactions on tight timelines.",
            body_style
        ))
        story.append(Spacer(1, 3))
        story.append(img_flow(chart_paths["c4"], w=6.7 * inch, h=3.25 * inch))
        story.append(Spacer(1, 5))

        story.append(Paragraph("2.4 Katz's Three Managerial Skills at Citadel", h2_style))
        story.append(Paragraph(
            "Robert Katz identified Technical, Human, and Conceptual skills as vital across management. At Citadel's senior level, "
            "Conceptual skill (synthesising macro regimes, cross-asset correlations, and capacity limits) and Technical skill (fluency "
            "in quantitative modelling, liquidity mechanics, and risk analytics) pair with Human skill (retaining specialists and coaching "
            "portfolio managers through drawdowns).",
            body_style
        ))
        story.append(PageBreak())

        # ==================== PAGE 6 ====================
        story.append(Paragraph("2.5 Visualising Katz Skills & Organisational Evolution", h1_style))
        story.append(img_flow(chart_paths["c5"], w=6.6 * inch, h=3.35 * inch))
        story.append(Spacer(1, 5))

        katz_rows = [
            ["Katz Skill", "Theoretical Definition", "Empirical Application at Citadel"],
            ["Technical Skill", "Proficiency in specialised methods, analytics & tools", "Fluency in quant signals, execution microstructure, derivatives & risk metrics"],
            ["Human Skill", "Ability to motivate, mentor & align diverse specialists", "Coaching PMs through drawdowns; uniting PhDs, engineers & traders"],
            ["Conceptual Skill", "Ability to see the whole enterprise & external system", "Balancing 5 strategies, pod autonomy, central tail-risk limits & capacity"],
        ]
        story.append(data_table(katz_rows, [1.3 * inch, 2.2 * inch, 3.5 * inch]))
        story.append(Spacer(1, 7))

        story.append(Paragraph("3. Organisational Approach Classification & Historical Evolution", h1_style))
        story.append(Paragraph(
            "Citadel is best classified as an adaptive Systems and Contingency organisation reinforced by Learning Organisation practices. "
            "Rather than relying on rigid classical bureaucracy, it operates as an interconnected system of autonomous trading pods, "
            "real-time data pipelines, and centralised risk controls that adapts as market regimes shift.",
            body_style
        ))
        story.append(Spacer(1, 3))
        story.append(img_flow(chart_paths["c6"], w=6.7 * inch, h=3.05 * inch))
        story.append(PageBreak())

        # ==================== PAGE 7 ====================
        story.append(Paragraph("3. Justification of Citadel's Management Approach", h1_style))

        story.append(Paragraph("3.1 Systems & Contingency Theory Fit", h2_style))
        story.append(Paragraph(
            "Systems theory views an organisation as interdependent subsystems exchanging information and capital with a dynamic environment. "
            "At Citadel, live market data feeds quantitative and fundamental pods while centralised risk engines aggregate exposures across "
            "asset classes so a move in one market is evaluated alongside the whole portfolio. Contingency theory holds that effective "
            "structure depends on environmental conditions; accordingly, Citadel adjusts leverage, risk budgets, and offensive versus "
            "defensive pacing as volatility and liquidity regimes change.",
            body_style
        ))

        story.append(Paragraph("3.2 Learning Organisation & Limits of Classical Bureaucracy", h2_style))
        story.append(Paragraph(
            "Peter Senge's learning organisation principles—systems thinking, continuous experimentation, team learning, and shared mental "
            "models—show up in post-trade reviews, cross-disciplinary collaboration, and rapid adaptation after softer periods such as "
            "2025's natural gas volatility. Pure classical bureaucracy would be too slow for modern markets, though formalised risk limits "
            "and compliance controls still provide essential structural guardrails.",
            body_style
        ))
        story.append(Spacer(1, 4))
        story.append(img_flow(chart_paths["c7"], w=6.7 * inch, h=3.45 * inch))
        story.append(PageBreak())

        # ==================== PAGE 8 ====================
        story.append(Paragraph("4. Current Management Challenge & Strategic Context", h1_style))
        story.append(Paragraph(
            "Challenge Identified - Managing Cross-Pod Crowding & Volatility Regimes Amid AI Scaling and Talent Competition: "
            "As multi-strategy platforms scale near ~$78 billion and deploy more AI and quantitative models across global markets, two "
            "linked challenges grow: (1) spotting and preventing subtle cross-pod factor or liquidity crowding before sudden market "
            "dislocations trigger correlated drawdowns, and (2) retaining top investment and engineering talent without relaxing "
            "risk discipline.",
            body_style
        ))
        story.append(Spacer(1, 3))
        story.append(img_flow(chart_paths["c8"], w=6.7 * inch, h=3.55 * inch))
        story.append(Spacer(1, 4))
        story.append(Paragraph(
            "Diagnostic Insight: While Citadel's real-time Risk Management Center and profit-distribution discipline are major strengths, "
            "sharp regime shifts—such as AI infrastructure repricings, commodity swings, or crowded multi-manager positioning—test how "
            "quickly cross-pod exposures are detected and rebalanced before liquidity tightens.",
            body_style
        ))
        story.append(PageBreak())

        # ==================== PAGE 9 ====================
        story.append(Paragraph("4.1 Stakeholder Alignment & Theory-Grounded Recommendation", h1_style))
        story.append(Paragraph(
            "Addressing this challenge requires balancing stakeholders with high power and high interest: institutional limited partners "
            "seeking consistent risk-adjusted returns and capacity discipline, portfolio managers and quants seeking autonomy and fair "
            "upside, and senior risk and executive leaders safeguarding institutional longevity.",
            body_style
        ))
        story.append(Spacer(1, 3))
        story.append(img_flow(chart_paths["c9"], w=6.7 * inch, h=3.4 * inch))
        story.append(Spacer(1, 4))

        story.append(Paragraph("Recommended Solution: Dynamic Crowding & Regime-Contingent Capital Governor", h2_style))
        story.append(Paragraph(
            "Implement a Dynamic Crowding & Regime-Contingent Capital Governor inside Citadel's Risk Management Center. Grounded in "
            "Contingency Theory, it automatically tightens liquidity-adjusted drawdown buffers and concentration limits when cross-market "
            "volatility or factor crowding rises, while expanding offensive budgets when dispersion is high and liquidity is deep. "
            "Grounded in Systems Theory and Learning Organisation principles, it pairs real-time cross-pod crowding telemetry with "
            "post-dislocation learning reviews and transparent PM risk-budget scorecards.",
            body_style
        ))
        story.append(PageBreak())

        # ==================== PAGE 10 ====================
        story.append(Paragraph("4.2 Implementation Roadmap, Evaluation & Conclusion", h1_style))
        story.append(img_flow(chart_paths["c10"], w=6.7 * inch, h=3.45 * inch))
        story.append(Spacer(1, 5))

        roadmap_rows = [
            ["Phase & Horizon", "Actionable Milestone", "Management Function / Theory Link"],
            ["Phase 1 (0-3 Mos)", "Deploy real-time cross-pod factor & liquidity crowding telemetry in Risk Center", "Controlling & Organising; Systems Theory"],
            ["Phase 2 (3-6 Mos)", "Calibrate regime-contingent risk & capital buffers for stressed volatility windows", "Planning; Contingency Theory"],
            ["Phase 3 (6-12 Mos)", "Institutionalise post-dislocation learning reviews & PM risk-efficiency scorecards", "Leading; Learning Organisation & Katz Human Skill"],
        ]
        story.append(data_table(roadmap_rows, [1.45 * inch, 3.25 * inch, 2.3 * inch]))
        story.append(Spacer(1, 6))

        story.append(Paragraph("Conclusion", h2_style))
        story.append(Paragraph(
            "Citadel shows how disciplined capital planning, specialised pod organising, high-conviction leadership, and rigorous "
            "real-time control enable a multi-strategy firm to perform across market cycles. By reinforcing its Risk Management Center "
            "with a regime-contingent crowding governor and structured learning feedback loops, Citadel can further strengthen capital "
            "resilience and long-term competitiveness.",
            body_style
        ))

        doc.build(story, onFirstPage=draw_page_chrome, onLaterPages=draw_page_chrome)
        return buffer.getvalue()


# ==============================================================================
# STREAMLIT UI
# ==============================================================================
st.set_page_config(page_title="Citadel Case Study Report (CO1)", layout="centered")
st.title("Port A — Case Study Analysis: Citadel (CO1, 15 Marks)")
st.write(
    "Generates the complete **10-page PDF report** with all **10 analytical charts**, "
    "official disclosures, and 2025–2026 financial news synthesis."
)

if st.button("Generate 10-Page PDF Report", type="primary"):
    with st.spinner("Generating all 10 charts and building the 10-page PDF..."):
        pdf_data = generate_pdf_bytes()
    st.success("10-page PDF report generated successfully!")
    st.download_button(
        label="Download Citadel_Case_Study_CO1.pdf",
        data=pdf_data,
        file_name="Citadel_Case_Study_CO1.pdf",
        mime="application/pdf",
    )
