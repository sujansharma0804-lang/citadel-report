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
from reportlab.lib.enums import TA_JUSTIFY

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
    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=300)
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
        ax.text(rx, ry + 0.06, title, ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")
        ax.text(rx, ry - 0.11, desc, ha="center", va="center", color="white", fontsize=6.4, linespacing=1.25)

    center_circle = patches.Circle((0, 0), 0.48, facecolor="white", edgecolor=NAVY, linewidth=2)
    ax.add_patch(center_circle)
    ax.text(0, 0.06, "CITADEL", ha="center", va="center", color=NAVY, fontsize=10, fontweight="bold")
    ax.text(0, -0.10, "Integrated Mgmt\nCycle (CO1)", ha="center", va="center", color=SLATE, fontsize=7.2)

    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.15, 1.15)
    plt.title("Chart 1: Citadel Four Management Functions Wheel", fontsize=10.5, fontweight="bold", color=NAVY, pad=6)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_2_evidence_matrix(path):
    fig, ax = plt.subplots(figsize=(7.2, 3.8), dpi=300)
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
        ax.scatter(x, y, s=260, color=col, edgecolors="white", linewidth=1.8, zorder=4)
        ax.text(x, y + 0.34, label, ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=col)
        ax.text(x, y - 0.38, note, ha="center", va="top", fontsize=6.5, color=DARK_TEXT)

    ax.set_xlim(5.5, 10.3)
    ax.set_ylim(6.5, 10.4)
    ax.set_xlabel("Strategic & Capital Impact Score (1-10)", fontsize=8.5, fontweight="bold", color=NAVY)
    ax.set_ylabel("Operational & Control Rigor Score (1-10)", fontsize=8.5, fontweight="bold", color=NAVY)
    ax.set_title("Chart 2: Four-Function Evidence Matrix (Citadel Case)", fontsize=10.5, fontweight="bold", color=NAVY, pad=8)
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

    fig, ax = plt.subplots(figsize=(6.8, 4.1), dpi=300, subplot_kw=dict(polar=True))
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)

    ax.plot(angles_loop, scores_loop, color=TEAL, linewidth=2.2)
    ax.fill(angles_loop, scores_loop, color=TEAL, alpha=0.25)

    ax.set_xticks(angles)
    ax.set_xticklabels(roles, fontsize=7.2, fontweight="bold", color=DARK_TEXT)
    ax.set_ylim(0, 10)
    ax.set_yticks([2, 4, 6, 8, 10])
    ax.set_yticklabels(["2", "4", "6", "8", "10"], fontsize=6.5, color=MID_GRAY)
    ax.set_title("Chart 3: Mintzberg Managerial Roles Radar (Ken Griffin)", fontsize=10, fontweight="bold", color=NAVY, pad=14)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_4_mintzberg_clusters(path):
    fig, ax = plt.subplots(figsize=(7.2, 3.7), dpi=300)
    clusters = [
        ("Interpersonal\nCluster", ["Figurehead", "Leader", "Liaison"], 8.3, NAVY),
        ("Informational\nCluster", ["Monitor", "Disseminator", "Spokesperson"], 8.2, TEAL),
        ("Decisional\nCluster", ["Entrepreneur", "Disturbance Handler", "Resource Allocator", "Negotiator"], 9.1, GOLD),
    ]

    x_positions = [1.8, 5.0, 8.2]
    for (cname, rlist, avg_s, col), x0 in zip(clusters, x_positions):
        box = patches.FancyBboxPatch(
            (x0 - 1.35, 1.0), 2.7, 5.2,
            boxstyle="round,pad=0.15,rounding_size=0.25",
            facecolor=col, edgecolor="none", alpha=0.12
        )
        ax.add_patch(box)
        header = patches.FancyBboxPatch(
            (x0 - 1.35, 5.3), 2.7, 0.9,
            boxstyle="round,pad=0.08,rounding_size=0.18",
            facecolor=col, edgecolor="none", alpha=0.92
        )
        ax.add_patch(header)
        ax.text(x0, 5.75, f"{cname} (Avg: {avg_s}/10)", ha="center", va="center", color="white", fontsize=8, fontweight="bold")

        y_cursor = 4.65
        for r in rlist:
            ax.text(x0, y_cursor, f"- {r}", ha="center", va="center", color=DARK_TEXT, fontsize=7.6, fontweight="bold")
            y_cursor -= 0.85

    ax.set_xlim(0, 10)
    ax.set_ylim(0.5, 6.7)
    ax.axis("off")
    plt.title("Chart 4: Mintzberg Three Role Clusters & Observed Emphasis", fontsize=10.2, fontweight="bold", color=NAVY, pad=6)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_5_katz_triangle(path):
    fig, ax = plt.subplots(figsize=(7.0, 3.9), dpi=300)
    ax.set_aspect("equal")
    ax.axis("off")

    top = (5.0, 6.2)
    bl = (1.5, 1.0)
    br = (8.5, 1.0)
    tri = patches.Polygon([top, bl, br], closed=True, facecolor="#F8FAFC", edgecolor=NAVY, linewidth=2)
    ax.add_patch(tri)

    circles = [
        (5.0, 4.45, 1.15, NAVY, "CONCEPTUAL\nSKILLS (38%)", "Cross-asset regime synthesis,\ncapital & tail-risk architecture"),
        (3.35, 2.05, 0.95, TEAL, "TECHNICAL\nSKILLS (34%)", "Quant modeling, execution\nmicrostructure & risk analytics"),
        (6.65, 2.05, 0.82, GOLD, "HUMAN\nSKILLS (28%)", "Talent retention, pod alignment\n& high-pressure coordination"),
    ]
    for cx, cy, rad, col, title, sub in circles:
        c = patches.Circle((cx, cy), rad, facecolor=col, edgecolor="white", linewidth=2, alpha=0.9)
        ax.add_patch(c)
        ax.text(cx, cy + 0.14, title, ha="center", va="center", color="white", fontsize=7.3, fontweight="bold")
        ax.text(cx, cy - 0.26, sub, ha="center", va="center", color="white", fontsize=5.6, linespacing=1.2)

    ax.set_xlim(0.5, 9.5)
    ax.set_ylim(0.3, 6.9)
    plt.title("Chart 5: Katz Managerial Skills Triangle (Senior Leadership Emphasis)", fontsize=10, fontweight="bold", color=NAVY, pad=6)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_6_approach_timeline(path):
    fig, ax = plt.subplots(figsize=(7.2, 3.4), dpi=300)
    milestones = [
        (1990, "Founding & Quant Core", "Systematic quantitative roots\n& disciplined risk mindset", NAVY),
        (2006, "Crisis Liquidity & Scale", "Distressed book absorption &\nmulti-strategy expansion", TEAL),
        (2016, "Pod Architecture & Tech", "Centralized real-time risk &\nspecialist pod autonomy", GOLD),
        (2026, "Adaptive Systems Leader", "~$78B capital, ~$3.5B profit return\n& rapid block-book execution", CORAL),
    ]

    ax.plot([1990, 2026], [0, 0], color=SLATE, linewidth=2.5, zorder=2)
    for yr, heading, desc, col in milestones:
        ax.scatter(yr, 0, s=180, color=col, edgecolor="white", linewidth=2, zorder=4)
        offset = 0.55 if yr in (1990, 2016) else -0.65
        va_align = "bottom" if offset > 0 else "top"
        ax.text(yr, offset, f"{yr}: {heading}\n{desc}", ha="center", va=va_align, fontsize=6.7, color=DARK_TEXT, fontweight="bold")

    ax.set_xlim(1985, 2031)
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
    fig, ax = plt.subplots(figsize=(7.2, 3.7), dpi=300)
    im = ax.imshow(matrix, cmap=cmap, aspect="auto", vmin=3, vmax=10)

    ax.set_xticks(np.arange(len(dimensions)))
    ax.set_yticks(np.arange(len(theories)))
    ax.set_xticklabels(dimensions, fontsize=7.5, fontweight="bold", color=DARK_TEXT, rotation=15, ha="right")
    ax.set_yticklabels(theories, fontsize=7.5, fontweight="bold", color=DARK_TEXT)

    for i in range(len(theories)):
        for j in range(len(dimensions)):
            val = matrix[i, j]
            txt_col = "white" if val >= 7.5 else DARK_TEXT
            ax.text(j, i, f"{val:.1f}", ha="center", va="center", color=txt_col, fontsize=7.5, fontweight="bold")

    cbar = plt.colorbar(im, ax=ax, fraction=0.035, pad=0.03)
    cbar.ax.tick_params(labelsize=6.5)
    cbar.set_label("Fit Score (1-10)", fontsize=7.5, fontweight="bold", color=NAVY)
    ax.set_title("Chart 7: Management Theory-Fit Heat Map for Citadel", fontsize=10, fontweight="bold", color=NAVY, pad=8)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_8_swot(path):
    fig, ax = plt.subplots(figsize=(7.2, 3.9), dpi=300)
    ax.axis("off")

    quads = [
        (0.02, 0.52, 0.46, 0.44, "#E6F4F1", TEAL, "STRENGTHS (Internal)",
         "- ~$78B capital & top multi-strategy track record\n- Real-time centralized risk & quant infrastructure\n- ~280 PhDs & high-conviction execution speed"),
        (0.52, 0.52, 0.46, 0.44, "#FEF6E4", GOLD, "WEAKNESSES (Internal)",
         "- Key-person / founder concentration risk\n- High compensation & attrition pressure for talent\n- Pod-level drawdowns can weigh on net returns"),
        (0.02, 0.02, 0.46, 0.44, "#E8EEF5", NAVY, "OPPORTUNITIES (External)",
         "- Distressed/dislocated portfolio block acquisitions\n- AI/ML alpha & automated risk-analytics scaling\n- Global cross-asset & regional expansion"),
        (0.52, 0.02, 0.46, 0.44, "#FDECE8", CORAL, "THREATS (External)",
         "- Crowded multi-manager pod strategies & leverage\n- Sharp commodity/rates/AI regime reversals\n- Intensifying quant/talent & regulatory scrutiny"),
    ]

    for x, y, w, h, bg, border, title, bullets in quads:
        rect = patches.FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.01,rounding_size=0.02",
            facecolor=bg, edgecolor=border, linewidth=1.6
        )
        ax.add_patch(rect)
        ax.text(x + 0.02, y + h - 0.06, title, ha="left", va="top", fontsize=8.2, fontweight="bold", color=border)
        ax.text(x + 0.02, y + h - 0.14, bullets, ha="left", va="top", fontsize=6.8, color=DARK_TEXT, linespacing=1.35)

    plt.suptitle("Chart 8: Strategic SWOT Quadrant - Citadel", fontsize=10.5, fontweight="bold", color=NAVY, y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_9_stakeholder_grid(path):
    fig, ax = plt.subplots(figsize=(7.2, 3.8), dpi=300)
    stakeholders = [
        ("Institutional LPs / Clients", 9.0, 8.8, NAVY),
        ("Portfolio Managers & Quants", 8.2, 9.4, TEAL),
        ("Senior Risk & Exec Leadership", 9.5, 9.6, GOLD),
        ("Regulators & Exchanges", 9.2, 6.5, CORAL),
        ("Counterparties & Prime Brokers", 7.8, 7.2, SLATE),
        ("University / PhD Pipeline", 4.2, 7.6, "#4A90E2"),
    ]

    ax.axhline(7.5, color=BORDER_GRAY, linestyle="--", linewidth=1)
    ax.axvline(7.0, color=BORDER_GRAY, linestyle="--", linewidth=1)
    ax.text(9.8, 9.9, "MANAGE CLOSELY", ha="right", va="top", fontsize=7, fontweight="bold", color=NAVY, alpha=0.6)
    ax.text(3.2, 9.9, "KEEP INFORMED", ha="left", va="top", fontsize=7, fontweight="bold", color=SLATE, alpha=0.6)

    for name, interest, power, col in stakeholders:
        ax.scatter(interest, power, s=210, color=col, edgecolors="white", linewidth=1.5, zorder=4)
        ax.text(interest, power - 0.36, name, ha="center", va="top", fontsize=6.8, fontweight="bold", color=DARK_TEXT)

    ax.set_xlim(3.0, 10.1)
    ax.set_ylim(5.5, 10.2)
    ax.set_xlabel("Interest / Engagement Level (1-10)", fontsize=8.5, fontweight="bold", color=NAVY)
    ax.set_ylabel("Influence / Power Level (1-10)", fontsize=8.5, fontweight="bold", color=NAVY)
    ax.set_title("Chart 9: Stakeholder Power-Interest Grid", fontsize=10.2, fontweight="bold", color=NAVY, pad=8)
    ax.grid(True, linestyle=":", alpha=0.4)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def make_chart_10_impact_feasibility(path):
    fig, ax = plt.subplots(figsize=(7.2, 3.8), dpi=300)
    options = [
        ("Rec 1 (Selected): Dynamic AI Crowding\n& Pod Capital Governor", 9.3, 8.1, TEAL),
        ("Rec 2: Automated Cross-Pod\nDrawdown Stress-Simulations", 8.5, 8.8, NAVY),
        ("Rec 3: Next-Gen Succession &\nLeadership Rotation Tracks", 8.0, 6.8, GOLD),
        ("Rec 4: Full Algorithmic Pod\nReplacement (High Disruption)", 7.2, 3.8, CORAL),
    ]

    ax.axvline(6.5, color=BORDER_GRAY, linestyle="--", linewidth=1)
    ax.axhline(7.5, color=BORDER_GRAY, linestyle="--", linewidth=1)
    ax.text(9.8, 9.9, "HIGH IMPACT / HIGH FEASIBILITY\n(Priority Execution)", ha="right", va="top",
            fontsize=6.8, fontweight="bold", color=TEAL)

    for label, feas, imp, col in options:
        ax.scatter(feas, imp, s=240, color=col, edgecolors="white", linewidth=1.6, zorder=4)
        ax.text(feas, imp - 0.35, label, ha="center", va="top", fontsize=6.7, fontweight="bold", color=DARK_TEXT)

    ax.set_xlim(3.0, 10.1)
    ax.set_ylim(3.0, 10.2)
    ax.set_xlabel("Implementation Feasibility Score (1-10)", fontsize=8.5, fontweight="bold", color=NAVY)
    ax.set_ylabel("Strategic Challenge Impact Score (1-10)", fontsize=8.5, fontweight="bold", color=NAVY)
    ax.set_title("Chart 10: Recommendation Impact-Feasibility Matrix", fontsize=10.2, fontweight="bold", color=NAVY, pad=8)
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
    canvas.setFont("Helvetica-Bold", 8)
    canvas.setFillColor(colors.HexColor(NAVY))
    canvas.drawString(42, height - 26, "PORT A - CASE STUDY ANALYSIS (CO1 | 15 MARKS) | CITADEL")
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor(MID_GRAY))
    canvas.drawRightString(width - 42, height - 26, "Management Principles & Organisational Practice")

    canvas.line(42, 32, width - 42, 32)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor(MID_GRAY))
    canvas.drawString(42, 20, "Sources: Citadel Official Disclosures, Risk/Talent Architecture & 2025-2026 Financial Press")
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
            "TitleStyle", parent=styles["Heading1"], fontSize=17, leading=21,
            textColor=colors.HexColor(NAVY), spaceAfter=4
        )
        h1_style = ParagraphStyle(
            "H1Style", parent=styles["Heading2"], fontSize=12.5, leading=15.5,
            textColor=colors.HexColor(NAVY), spaceBefore=5, spaceAfter=4
        )
        h2_style = ParagraphStyle(
            "H2Style", parent=styles["Heading3"], fontSize=10.2, leading=13,
            textColor=colors.HexColor(TEAL), spaceBefore=4, spaceAfter=3
        )
        body_style = ParagraphStyle(
            "BodyStyle", parent=styles["Normal"], fontSize=9.0, leading=12.6,
            textColor=colors.HexColor(DARK_TEXT), alignment=TA_JUSTIFY, spaceAfter=4.5
        )
        bullet_style = ParagraphStyle(
            "BulletStyle", parent=body_style, leftIndent=12, firstLineIndent=-8, spaceAfter=3
        )

        def img_flow(p, w=6.75 * inch, h=3.6 * inch):
            return Image(p, width=w, height=h)

        def data_table(rows, col_widths):
            t = Table(rows, colWidths=col_widths, repeatRows=1)
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(NAVY)),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, 0), 8.0),
                ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
                ("FONTSIZE", (0, 1), (-1, -1), 7.6),
                ("LEADING", (0, 0), (-1, -1), 10.2),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor(LIGHT_BG)]),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor(BORDER_GRAY)),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 3.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
                ("LEFTPADDING", (0, 0), (-1, -1), 4.5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4.5),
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
            ["Source Category", "Document / Report Reference (2025-2026)", "Key Empirical Evidence Used in Case Analysis"],
            ["Company Website & Disclosures", "Citadel Corporate Overview, Investment Strategies & Risk Management Disclosures", "Five core strategies (Commodities, Credit & Convertibles, Equities, Fixed Income & Macro, GQS); centralised Risk Management Center; 40%+ advanced degrees (~280 PhDs)."],
            ["Annual Investor Performance Data", "Citadel Capital & Flagship Fund Investor Reporting (2017-2026)", "~$78B investment capital (Nov 2026); ~$33B returned to clients (2017-2025); strong 2026 flagship Wellington rebound following 2025 volatility."],
            ["News Article 1 (Last 2 Years)", "Financial Press Reporting on Citadel Profit Distributions (Late 2026)", "Citadel plans to return ~$3.5B in client profits at year-end 2026 to keep capital aligned with alpha opportunities and avoid strategy crowding."],
            ["News Article 2 (Last 2 Years)", "Financial Press Reporting on Situational Awareness Book Deal (July 2026)", "Citadel rapidly evaluated, acquired, and unwound Situational Awareness's public equities portfolio in ~40 hours during late July 2026."],
        ]
        story.append(data_table(evidence_rows, [1.45 * inch, 2.35 * inch, 3.2 * inch]))
        story.append(Spacer(1, 6))

        story.append(Paragraph("Executive Overview", h1_style))
        story.append(Paragraph(
            "Founded in 1990 by Kenneth C. Griffin, Citadel operates as one of the world's premier multi-strategy alternative investment firms. "
            "Because Citadel is a privately held partnership rather than a publicly listed corporation, its institutional architecture is documented "
            "through official strategy and risk disclosures, investor capital communications, and audited reporting in major financial publications. "
            "Rather than maximising assets under management indiscriminately, Citadel pairs autonomous portfolio-manager (PM) pods with centralised "
            "real-time risk surveillance, proprietary quantitative engineering, and disciplined capital capacity management.",
            body_style
        ))
        story.append(Spacer(1, 4))
        story.append(img_flow(chart_paths["c1"], w=6.7 * inch, h=3.45 * inch))
        story.append(PageBreak())

        # ==================== PAGE 2 ====================
        story.append(Paragraph("1. Four Management Functions & Evidence-Backed Examples", h1_style))
        story.append(Paragraph(
            "Classical and modern management theory divides core managerial responsibility into four interdependent functions: Planning, Organising, "
            "Leading, and Controlling. At Citadel, these four functions operate as an integrated governance loop connecting strategic capital allocation, "
            "specialised team design, high-conviction leadership, and automated real-time risk control.",
            body_style
        ))

        story.append(Paragraph("1.1 Planning - Capital Capacity & Profit Distribution Discipline", h2_style))
        story.append(Paragraph(
            "Planning establishes long-term strategic objectives, capital budgets, and risk parameters ahead of market execution. In multi-strategy "
            "asset management, excessive capital growth can dilute returns by forcing portfolio managers into crowded trades. Citadel addresses this "
            "through proactive capacity planning: having returned roughly $33 billion in profits to investors between 2017 and 2025, the firm planned "
            "an additional ~$3.5 billion profit distribution in late 2026 alongside ~$78 billion in managed capital.",
            body_style
        ))

        story.append(Paragraph("1.2 Organising - Multi-Strategy Pods & Specialist Risk Architecture", h2_style))
        story.append(Paragraph(
            "Organising defines departmentalisation, authority boundaries, and cross-functional coordination. Citadel organises investment activity "
            "across five core strategies—Commodities, Credit & Convertibles, Equities, Fixed Income & Macro, and Global Quantitative Strategies (GQS)—"
            "supported by shared technology, quantitative research, and asset-class-specialist risk teams. With over 40% of personnel holding advanced "
            "degrees and roughly 280 PhDs spanning more than 60 disciplines, Citadel balances decentralised pod autonomy with centralised infrastructure.",
            body_style
        ))
        story.append(Spacer(1, 4))
        story.append(img_flow(chart_paths["c2"], w=6.7 * inch, h=3.55 * inch))
        story.append(PageBreak())

        # ==================== PAGE 3 ====================
        story.append(Paragraph("1. Four Management Functions (Continued)", h1_style))

        story.append(Paragraph("1.3 Leading - High-Conviction Execution & Meritocratic Idea Flow", h2_style))
        story.append(Paragraph(
            "Leading aligns human talent, sets cultural standards, and guides decisive action under uncertainty. Citadel's leadership culture emphasises "
            "an idea meritocracy in which analytical rigour outweighs seniority, empowering portfolio managers to size high-conviction positions within "
            "clear guardrails. During acute market dislocations, leadership shifts rapidly from defence to offence—demonstrated in late July 2026 when "
            "Citadel evaluated, acquired, and unwound the public equities book of Situational Awareness within roughly 40 hours.",
            body_style
        ))

        story.append(Paragraph("1.4 Controlling - Real-Time Risk Center & Drawdown Governance", h2_style))
        story.append(Paragraph(
            "Controlling measures live performance against predefined standards and triggers corrective intervention before isolated losses compound. "
            "Citadel's Risk Management Center continuously aggregates intraday exposures across pods, runs automated multi-factor stress tests, monitors "
            "liquidity and concentration limits, and enforces strict pod-level drawdown thresholds so capital is preserved during volatile regimes.",
            body_style
        ))
        story.append(Spacer(1, 5))

        func_table_rows = [
            ["Function", "Core Managerial Purpose", "Citadel Empirical Evidence (2025-2026)", "Strategic Outcome"],
            ["Planning", "Set targets & allocate capital", "~$78B capital; ~$3.5B profit return planned (late 2026); ~$33B returned (2017-2025)", "Preserves alpha & prevents overcrowding"],
            ["Organising", "Align teams, pods & systems", "5 strategies + quant/tech + ~280 PhDs & specialist risk teams", "Scalable specialisation & speed"],
            ["Leading", "Align culture & drive action", "Meritocratic idea culture; ~40-hr execution on July 2026 Situational Awareness book", "Decisive execution under pressure"],
            ["Controlling", "Monitor & enforce limits", "Risk Management Center intraday monitoring, stress tests & pod drawdown stops", "Early containment of tail drawdowns"],
        ]
        story.append(data_table(func_table_rows, [1.05 * inch, 1.45 * inch, 2.55 * inch, 1.95 * inch]))
        story.append(Spacer(1, 7))
        story.append(Paragraph(
            "Synthesis: Citadel's competitive edge stems from tight functional synchronisation—Planning sets capacity boundaries, Organising isolates "
            "strategy expertise, Leading accelerates crisis execution, and Controlling prevents single-pod drawdowns from threatening firm stability.",
            body_style
        ))
        story.append(PageBreak())

        # ==================== PAGE 4 ====================
        story.append(Paragraph("2. Mintzberg's Managerial Roles - Founder & CEO Ken Griffin", h1_style))
        story.append(Paragraph(
            "Henry Mintzberg demonstrated that senior executives perform ten interrelated roles grouped into Interpersonal, Informational, and Decisional "
            "clusters. As Founder and CEO of Citadel, Kenneth C. Griffin exhibits particularly pronounced engagement in Decisional and Informational roles "
            "while anchoring institutional credibility across global capital markets.",
            body_style
        ))

        story.append(Paragraph("2.1 Interpersonal Cluster (Figurehead, Leader, Liaison)", h2_style))
        story.append(Paragraph(
            "- Figurehead & Leader: Represents Citadel's institutional standing globally while setting rigorous analytical expectations, coaching "
            "portfolio managers in risk-adjusted sizing, and reinforcing a culture where rigorous evidence prevails over hierarchy.",
            bullet_style
        ))
        story.append(Paragraph(
            "- Liaison: Cultivates deep networks across global financial centres, institutional allocators, academic research pipelines, and "
            "senior leadership across Citadel's investment and engineering divisions.",
            bullet_style
        ))

        story.append(Paragraph("2.2 Informational Cluster (Monitor, Disseminator, Spokesperson)", h2_style))
        story.append(Paragraph(
            "- Monitor: Maintains close visibility into market microstructure, cross-asset volatility, and real-time risk telemetry rather than "
            "operating solely through delayed summary reports.",
            bullet_style
        ))
        story.append(Paragraph(
            "- Disseminator & Spokesperson: Communicates risk posture, capital return policies, and macroeconomic perspectives to internal investment "
            "teams as well as external institutional investors and policy forums.",
            bullet_style
        ))
        story.append(Spacer(1, 4))
        story.append(img_flow(chart_paths["c3"], w=6.5 * inch, h=3.75 * inch))
        story.append(PageBreak())

        # ==================== PAGE 5 ====================
        story.append(Paragraph("2. Mintzberg Clusters & Katz's Managerial Skills", h1_style))

        story.append(Paragraph("2.3 Decisional Cluster (Entrepreneur, Disturbance Handler, Resource Allocator, Negotiator)", h2_style))
        story.append(Paragraph(
            "Decisional roles sit at the core of Citadel's performance engine. As Entrepreneur, leadership identifies asymmetric market opportunities "
            "and expands quantitative and fundamental capabilities; as Disturbance Handler, it acts decisively during liquidity shocks and forced "
            "liquidations (illustrated by the rapid July 2026 Situational Awareness equities book transaction); as Resource Allocator, it dynamically "
            "adjusts capital and risk budgets across pods; and as Negotiator, it structures complex institutional block trades under tight deadlines.",
            body_style
        ))
        story.append(Spacer(1, 4))
        story.append(img_flow(chart_paths["c4"], w=6.7 * inch, h=3.45 * inch))
        story.append(Spacer(1, 6))

        story.append(Paragraph("2.4 Katz's Three Managerial Skills at Citadel", h2_style))
        story.append(Paragraph(
            "Robert Katz categorised essential managerial competencies into Technical, Human, and Conceptual skills. At Citadel's executive tier, "
            "Conceptual skill (synthesising macroeconomic regimes, cross-asset correlations, and fund capacity discipline) and Technical skill "
            "(fluency in quantitative modelling, market liquidity mechanics, and risk analytics) operate alongside Human skill (retaining elite "
            "specialists and coaching portfolio managers through high-stress drawdowns).",
            body_style
        ))
        story.append(PageBreak())

        # ==================== PAGE 6 ====================
        story.append(Paragraph("2.5 Visualising Katz Skills & Organisational Evolution", h1_style))
        story.append(img_flow(chart_paths["c5"], w=6.6 * inch, h=3.65 * inch))
        story.append(Spacer(1, 6))

        katz_rows = [
            ["Katz Skill", "Theoretical Definition", "Empirical Application at Citadel"],
            ["Technical Skill", "Proficiency in specialised methods, analytics & tools", "Mastery of quantitative signals, execution microstructure, derivatives & risk metrics"],
            ["Human Skill", "Ability to motivate, mentor & align diverse specialists", "Coaching PMs through drawdowns; uniting PhDs, software engineers & fundamental traders"],
            ["Conceptual Skill", "Ability to see the whole enterprise & external system", "Balancing 5 strategies, pod autonomy, centralised tail-risk limits & capital capacity"],
        ]
        story.append(data_table(katz_rows, [1.3 * inch, 2.2 * inch, 3.5 * inch]))
        story.append(Spacer(1, 8))

        story.append(Paragraph("3. Organisational Approach Classification & Historical Evolution", h1_style))
        story.append(Paragraph(
            "Citadel is best classified as an adaptive Systems and Contingency organisation reinforced by Learning Organisation practices. Rather than "
            "relying on rigid classical bureaucracy, it treats the firm as an interconnected socio-technical system of autonomous trading pods, "
            "real-time data pipelines, and centralised risk controls that continuously adapts to shifting market regimes.",
            body_style
        ))
        story.append(Spacer(1, 4))
        story.append(img_flow(chart_paths["c6"], w=6.7 * inch, h=3.2 * inch))
        story.append(PageBreak())

        # ==================== PAGE 7 ====================
        story.append(Paragraph("3. Justification of Citadel's Management Approach", h1_style))

        story.append(Paragraph("3.1 Systems & Contingency Theory Fit", h2_style))
        story.append(Paragraph(
            "Systems theory views an organisation as interdependent subsystems exchanging information and capital with a dynamic environment. "
            "At Citadel, live market data feeds quantitative and fundamental pods while centralised risk engines aggregate exposures across asset "
            "classes so a shock in one sector is evaluated in the context of the entire portfolio. Contingency theory holds that optimal structure "
            "depends on environmental turbulence; accordingly, Citadel dynamically adjusts leverage, risk budgets, and offensive versus defensive "
            "posture as volatility and liquidity regimes evolve.",
            body_style
        ))

        story.append(Paragraph("3.2 Learning Organisation & Limits of Classical Bureaucracy", h2_style))
        story.append(Paragraph(
            "Peter Senge's learning organisation principles—systems thinking, continuous experimentation, team learning, and shared mental models—"
            "are visible in Citadel's structured post-trade reviews, cross-disciplinary research pods, and rapid adaptation following challenging "
            "periods such as 2025's natural gas volatility. Pure classical bureaucracy would be far too slow for modern electronic markets, though "
            "codified risk limits and compliance controls still supply vital structural guardrails.",
            body_style
        ))
        story.append(Spacer(1, 5))
        story.append(img_flow(chart_paths["c7"], w=6.7 * inch, h=3.65 * inch))
        story.append(PageBreak())

        # ==================== PAGE 8 ====================
        story.append(Paragraph("4. Current Management Challenge & Strategic Context", h1_style))
        story.append(Paragraph(
            "Challenge Identified - Managing Cross-Pod Crowding & Volatility Regimes Amid AI Scaling and Talent Competition: "
            "As multi-strategy platforms reach ~78 billion dollars in scale and deploy increasingly sophisticated AI and quantitative models across "
            "global markets, two coupled management challenges intensify: (1) detecting and preventing subtle cross-pod factor or liquidity crowding "
            "before sudden market dislocations trigger correlated drawdowns, and (2) retaining high-performing investment and engineering talent "
            "without relaxing risk discipline.",
            body_style
        ))
        story.append(Spacer(1, 4))
        story.append(img_flow(chart_paths["c8"], w=6.7 * inch, h=3.75 * inch))
        story.append(Spacer(1, 5))
        story.append(Paragraph(
            "Diagnostic Insight: While Citadel's real-time Risk Management Center and profit-distribution discipline are major competitive strengths, "
            "rapid regime shifts—such as AI infrastructure repricings, energy/commodity swings, or crowded multi-manager positioning—test how fast "
            "cross-pod correlations are flagged and rebalanced before market liquidity tightens.",
            body_style
        ))
        story.append(PageBreak())

        # ==================== PAGE 9 ====================
        story.append(Paragraph("4.1 Stakeholder Alignment & Theory-Grounded Recommendation", h1_style))
        story.append(Paragraph(
            "Resolving this challenge requires aligning stakeholders with high power and high interest: institutional limited partners seeking "
            "durable risk-adjusted returns and disciplined fund capacity, portfolio managers and quants seeking autonomy and transparent upside, "
            "and senior risk and executive leaders safeguarding institutional longevity.",
            body_style
        ))
        story.append(Spacer(1, 4))
        story.append(img_flow(chart_paths["c9"], w=6.7 * inch, h=3.55 * inch))
        story.append(Spacer(1, 5))

        story.append(Paragraph("Recommended Solution: Dynamic Crowding & Regime-Contingent Capital Governor", h2_style))
        story.append(Paragraph(
            "Implement a unified Dynamic Crowding & Regime-Contingent Capital Governor integrated directly into Citadel's Risk Management Center. "
            "Grounded in Contingency Theory, the governor automatically tightens liquidity-adjusted drawdown buffers and factor-concentration limits "
            "when implied cross-market volatility or multi-manager crowding spikes, while expanding offensive capital budgets when dispersion is high "
            "and liquidity is deep. Grounded in Systems Theory and Learning Organisation principles, it pairs real-time cross-pod crowding telemetry "
            "with structured post-dislocation learning loops and transparent PM risk-budget scorecards.",
            body_style
        ))
        story.append(PageBreak())

        # ==================== PAGE 10 ====================
        story.append(Paragraph("4.2 Implementation Roadmap, Evaluation & Conclusion", h1_style))
        story.append(img_flow(chart_paths["c10"], w=6.7 * inch, h=3.6 * inch))
        story.append(Spacer(1, 6))

        roadmap_rows = [
            ["Phase & Horizon", "Actionable Milestone", "Management Function / Theory Link"],
            ["Phase 1 (0-3 Mos)", "Deploy real-time cross-pod factor & liquidity crowding telemetry in Risk Center", "Controlling & Organising; Systems Theory"],
            ["Phase 2 (3-6 Mos)", "Calibrate regime-contingent risk & capital buffers for stressed volatility windows", "Planning; Contingency Theory"],
            ["Phase 3 (6-12 Mos)", "Institutionalise post-dislocation learning reviews & PM risk-efficiency scorecards", "Leading; Learning Organisation & Katz Human Skill"],
        ]
        story.append(data_table(roadmap_rows, [1.45 * inch, 3.25 * inch, 2.3 * inch]))
        story.append(Spacer(1, 7))

        story.append(Paragraph("Conclusion", h2_style))
        story.append(Paragraph(
            "Citadel demonstrates how disciplined capital planning, specialised pod organising, high-conviction leadership, and rigorous real-time "
            "control enable a multi-strategy firm to outperform across market cycles. By reinforcing its existing Risk Management Center with a "
            "regime-contingent crowding governor and structured learning feedback loops, Citadel can further protect capital resilience and sustain "
            "its long-term competitive edge.",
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
