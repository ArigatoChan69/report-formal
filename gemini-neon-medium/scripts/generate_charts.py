#!/usr/bin/env python3
"""
PROJECT ATLAS — Publication-Grade Chart, Vector Diagram & Cover Artwork Generator.

Generates:
  - Procedural vector cover illustration (SVG + 300 DPI PNG)
  - 4 original technical architecture vector diagrams (SVG + 300 DPI PNG via CairoSVG)
  - 18 data-driven publication charts (SVG + 300 DPI PNG via Matplotlib)
  - Separate underlying chart data CSVs in data/processed/chart_data/

All visuals use the PROJECT ATLAS editorial palette and deterministic seeds.
"""

import math
import random
from pathlib import Path

import cairosvg
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
import yaml

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CLEAN_DIR = DATA_DIR / "cleaned"
PROC_DIR = DATA_DIR / "processed"
CHART_DATA_DIR = PROC_DIR / "chart_data"
CHARTS_DIR = BASE_DIR / "assets" / "charts"
DIAGRAMS_DIR = BASE_DIR / "assets" / "diagrams"
ILLUS_DIR = BASE_DIR / "assets" / "illustrations"

# Editorial Palette
NAVY = "#10243E"
BLUE = "#2457A6"
TEAL = "#087F83"
GOLD = "#B88934"
TEXT = "#202B38"
SUBTEXT = "#526071"
LIGHT_BG = "#F2F5F8"
DIVIDER = "#D6DFE8"
WHITE = "#FFFFFF"
SLATE = "#64748B"
CORAL = "#C0564B"  # Muted colour-blind-safe accent for contrast

PALETTE = [NAVY, BLUE, TEAL, GOLD, "#5C6BC0", "#2E7D6F", CORAL, SLATE]

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Inter", "DejaVu Sans", "Liberation Sans"],
    "axes.edgecolor": DIVIDER,
    "axes.linewidth": 0.9,
    "axes.titlesize": 12.5,
    "axes.titleweight": "bold",
    "axes.titlecolor": NAVY,
    "axes.labelsize": 10,
    "axes.labelcolor": TEXT,
    "xtick.color": SUBTEXT,
    "ytick.color": SUBTEXT,
    "xtick.labelsize": 8.8,
    "ytick.labelsize": 8.8,
    "grid.color": DIVIDER,
    "grid.linestyle": "--",
    "grid.linewidth": 0.6,
    "figure.facecolor": WHITE,
    "axes.facecolor": WHITE,
    "legend.frameon": True,
    "legend.facecolor": WHITE,
    "legend.edgecolor": DIVIDER,
    "legend.fontsize": 8.5,
})


def save_fig(fig: plt.Figure, out_stem: Path, source_note: str) -> None:
    fig.text(0.01, 0.01, source_note, fontsize=7.5, color=SUBTEXT, style="italic", ha="left", va="bottom")
    fig.tight_layout(rect=[0.0, 0.04, 1.0, 0.98])
    fig.savefig(out_stem.with_suffix(".svg"), format="svg", bbox_inches="tight")
    fig.savefig(out_stem.with_suffix(".png"), format="png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def render_svg_file(svg_text: str, out_stem: Path, width_px: int = 2100) -> None:
    svg_path = out_stem.with_suffix(".svg")
    png_path = out_stem.with_suffix(".png")
    svg_path.write_text(svg_text, encoding="utf-8")
    cairosvg.svg2png(bytestring=svg_text.encode("utf-8"), write_to=str(png_path), output_width=width_px)


# ============================================================================
# PROCEDURAL COVER ARTWORK (SVG -> 300 DPI PNG)
# ============================================================================
def generate_cover_artwork() -> None:
    rng = random.Random(42)
    w, h = 900, 380
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
        f'<rect width="{w}" height="{h}" fill="{NAVY}" rx="6"/>',
    ]
    # Subtle technical grid
    for x in range(45, w, 45):
        lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{h}" stroke="#1C3554" stroke-width="0.7"/>')
    for y in range(45, h, 45):
        lines.append(f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="#1C3554" stroke-width="0.7"/>')

    # Evolving computational graph: left (sparse mathematical graph) -> right (dense structured neural network)
    layers = [
        (80, 3, 22),
        (195, 5, 20),
        (320, 7, 18),
        (455, 9, 16),
        (595, 11, 15),
        (730, 8, 16),
        (835, 4, 18),
    ]
    layer_nodes = []
    for lx, count, pad in layers:
        ys = np.linspace(55, h - 55, count)
        nodes = [(lx + rng.uniform(-6, 6), float(y) + rng.uniform(-4, 4)) for y in ys]
        layer_nodes.append(nodes)

    # Edges between adjacent layers
    for i in range(len(layer_nodes) - 1):
        left_n = layer_nodes[i]
        right_n = layer_nodes[i + 1]
        for x1, y1 in left_n:
            for x2, y2 in right_n:
                dist = math.hypot(x2 - x1, y2 - y1)
                if dist < 175 or rng.random() < 0.25:
                    col = TEAL if (i >= 3 and rng.random() < 0.35) else (GOLD if rng.random() < 0.12 else BLUE)
                    op = 0.22 + 0.25 * (i / len(layer_nodes))
                    lines.append(
                        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                        f'stroke="{col}" stroke-opacity="{op:.2f}" stroke-width="1.05"/>'
                    )

    # Nodes with clean geometric rings
    for i, nodes in enumerate(layer_nodes):
        for x, y in nodes:
            r = 4.2 if i < 3 else (5.0 if i < 5 else 4.6)
            fill = GOLD if (i == 6) else (TEAL if i in (3, 4) else "#4E89E8")
            lines.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 3:.1f}" fill="{fill}" fill-opacity="0.16"/>')
            lines.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{WHITE}" stroke-width="0.9"/>')

    # Minimal axis annotation along bottom
    labels = ["2017  Attention", "2020  Scaling", "2022  RLHF", "2024  Multimodal", "2025  Test-Time RL", "2026  Agents"]
    xs = np.linspace(80, 820, len(labels))
    for lx, lbl in zip(xs, labels):
        lines.append(
            f'<text x="{lx:.1f}" y="{h - 16}" fill="#9FB3C8" font-family="Inter, DejaVu Sans" '
            f'font-size="10.5" text-anchor="middle" letter-spacing="0.5">{lbl}</text>'
        )
    lines.append("</svg>")
    render_svg_file("\n".join(lines), ILLUS_DIR / "cover_artwork", width_px=2200)


# ============================================================================
# 4 ORIGINAL TECHNICAL VECTOR DIAGRAMS (SVG + PNG)
# ============================================================================
def generate_diagrams() -> None:
    # Figure 2: Simplified Transformer Architecture
    svg_f2 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 440" width="920" height="440">
    <rect width="920" height="440" fill="{WHITE}"/>
    <text x="460" y="28" font-family="Inter, DejaVu Sans" font-size="16" font-weight="bold" fill="{NAVY}" text-anchor="middle">Figure 2: Simplified Decoder-Only Transformer Block &amp; Scaled Dot-Product Attention</text>
    <defs>
      <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="{NAVY}"/>
      </marker>
    </defs>
    <!-- Left Column: Token Pipeline -->
    <rect x="30" y="55" width="390" height="345" rx="8" fill="{LIGHT_BG}" stroke="{DIVIDER}" stroke-width="1.2"/>
    <text x="225" y="78" font-family="Inter, DejaVu Sans" font-size="12" font-weight="bold" fill="{NAVY}" text-anchor="middle">Autoregressive Transformer Stack (L Layers)</text>

    <rect x="60" y="345" width="330" height="36" rx="5" fill="{NAVY}"/>
    <text x="225" y="367" font-family="Inter, DejaVu Sans" font-size="10.2" fill="{WHITE}" text-anchor="middle">Input Tokens → Embeddings + RoPE Encoding</text>

    <rect x="60" y="275" width="330" height="46" rx="5" fill="{BLUE}"/>
    <text x="225" y="295" font-family="Inter, DejaVu Sans" font-size="11" font-weight="bold" fill="{WHITE}" text-anchor="middle">RMSNorm + Masked Multi-Head Attention</text>
    <text x="225" y="311" font-family="Inter, DejaVu Sans" font-size="9.5" fill="#DCE8F8" text-anchor="middle">(GQA / Multi-Head Latent Attention + KV Cache)</text>

    <rect x="60" y="205" width="330" height="46" rx="5" fill="{TEAL}"/>
    <text x="225" y="225" font-family="Inter, DejaVu Sans" font-size="11" font-weight="bold" fill="{WHITE}" text-anchor="middle">RMSNorm + Feed-Forward / Sparse MoE Layer</text>
    <text x="225" y="241" font-family="Inter, DejaVu Sans" font-size="9.5" fill="#D4F0F1" text-anchor="middle">(SwiGLU Activation + Residual Skip Connection)</text>

    <rect x="60" y="135" width="330" height="42" rx="5" fill="{WHITE}" stroke="{NAVY}" stroke-width="1.4"/>
    <text x="225" y="154" font-family="Inter, DejaVu Sans" font-size="11" font-weight="bold" fill="{NAVY}" text-anchor="middle">Repeat × L Layers (e.g., 32–128 Blocks)</text>
    <text x="225" y="169" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Residual Stream Maintains Token Representations</text>

    <rect x="60" y="88" width="330" height="32" rx="5" fill="{GOLD}"/>
    <text x="225" y="108" font-family="Inter, DejaVu Sans" font-size="10.2" font-weight="bold" fill="{WHITE}" text-anchor="middle">Linear Projection + Softmax → Next-Token Probs</text>

    <line x1="225" y1="345" x2="225" y2="325" stroke="{NAVY}" stroke-width="1.6" marker-end="url(#arr)"/>
    <line x1="225" y1="275" x2="225" y2="255" stroke="{NAVY}" stroke-width="1.6" marker-end="url(#arr)"/>
    <line x1="225" y1="205" x2="225" y2="181" stroke="{NAVY}" stroke-width="1.6" marker-end="url(#arr)"/>
    <line x1="225" y1="135" x2="225" y2="124" stroke="{NAVY}" stroke-width="1.6" marker-end="url(#arr)"/>

    <!-- Right Column: Attention Zoom -->
    <rect x="460" y="55" width="430" height="345" rx="8" fill="{LIGHT_BG}" stroke="{DIVIDER}" stroke-width="1.2"/>
    <text x="675" y="78" font-family="Inter, DejaVu Sans" font-size="12" font-weight="bold" fill="{NAVY}" text-anchor="middle">Scaled Dot-Product Self-Attention Detail</text>

    <rect x="495" y="330" width="90" height="36" rx="5" fill="{BLUE}"/>
    <text x="540" y="352" font-family="Inter, DejaVu Sans" font-size="11" font-weight="bold" fill="{WHITE}" text-anchor="middle">Query (Q)</text>
    <rect x="630" y="330" width="90" height="36" rx="5" fill="{BLUE}"/>
    <text x="675" y="352" font-family="Inter, DejaVu Sans" font-size="11" font-weight="bold" fill="{WHITE}" text-anchor="middle">Key (K)</text>
    <rect x="765" y="330" width="90" height="36" rx="5" fill="{TEAL}"/>
    <text x="810" y="352" font-family="Inter, DejaVu Sans" font-size="11" font-weight="bold" fill="{WHITE}" text-anchor="middle">Value (V)</text>

    <rect x="520" y="255" width="185" height="38" rx="5" fill="{WHITE}" stroke="{BLUE}" stroke-width="1.4"/>
    <text x="612" y="278" font-family="Inter, DejaVu Sans" font-size="10.5" font-weight="bold" fill="{NAVY}" text-anchor="middle">MatMul (Q · K<tspan baseline-shift="super" font-size="7.5">T</tspan>) / √d<tspan baseline-shift="sub" font-size="7.5">k</tspan></text>

    <rect x="520" y="192" width="185" height="36" rx="5" fill="{WHITE}" stroke="{NAVY}" stroke-width="1.4"/>
    <text x="612" y="214" font-family="Inter, DejaVu Sans" font-size="10.5" fill="{NAVY}" text-anchor="middle">Causal Mask + Softmax</text>

    <rect x="570" y="122" width="210" height="38" rx="5" fill="{NAVY}"/>
    <text x="675" y="145" font-family="Inter, DejaVu Sans" font-size="11" font-weight="bold" fill="{WHITE}" text-anchor="middle">Weighted Sum (Attention × V)</text>

    <rect x="495" y="86" width="360" height="24" rx="4" fill="{WHITE}" stroke="{DIVIDER}"/>
    <text x="675" y="102" font-family="DejaVu Sans Mono, monospace" font-size="9.5" fill="{TEXT}" text-anchor="middle">Attention(Q,K,V) = softmax(Q·K^T / sqrt(d_k) + M) · V</text>

    <line x1="540" y1="330" x2="575" y2="297" stroke="{NAVY}" stroke-width="1.4" marker-end="url(#arr)"/>
    <line x1="675" y1="330" x2="645" y2="297" stroke="{NAVY}" stroke-width="1.4" marker-end="url(#arr)"/>
    <line x1="612" y1="255" x2="612" y2="232" stroke="{NAVY}" stroke-width="1.4" marker-end="url(#arr)"/>
    <line x1="612" y1="192" x2="645" y2="164" stroke="{NAVY}" stroke-width="1.4" marker-end="url(#arr)"/>
    <line x1="810" y1="330" x2="735" y2="164" stroke="{TEAL}" stroke-width="1.5" marker-end="url(#arr)"/>

    <text x="30" y="424" font-family="Inter, DejaVu Sans" font-size="9" font-style="italic" fill="{SUBTEXT}">Source: Original technical schematic adapted from Vaswani et al. (2017) [S01] and modern decoder-only LLM architectures (2024–2026) [S17].</text>
    </svg>'''
    render_svg_file(svg_f2, DIAGRAMS_DIR / "fig02_transformer_architecture", width_px=2100)

    # Figure 3: AI Training, Post-Training RL & Inference Workflow
    svg_f3 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 340" width="920" height="340">
    <rect width="920" height="340" fill="{WHITE}"/>
    <text x="460" y="28" font-family="Inter, DejaVu Sans" font-size="16" font-weight="bold" fill="{NAVY}" text-anchor="middle">Figure 3: Modern Frontier AI Lifecycle — Pre-Training, Post-Training RL &amp; Test-Time Inference</text>
    <defs>
      <marker id="arr3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="{NAVY}"/>
      </marker>
    </defs>
    <!-- Stage 1 -->
    <rect x="25" y="65" width="195" height="215" rx="7" fill="{LIGHT_BG}" stroke="{NAVY}" stroke-width="1.4"/>
    <rect x="25" y="65" width="195" height="34" rx="7" fill="{NAVY}"/>
    <text x="122" y="87" font-family="Inter, DejaVu Sans" font-size="11.5" font-weight="bold" fill="{WHITE}" text-anchor="middle">1. Pre-Training</text>
    <text x="122" y="122" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">Trillions of web, code,</text>
    <text x="122" y="138" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">scientific &amp; multimodal</text>
    <text x="122" y="154" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">tokens (10²⁵–10²⁷ FLOPs)</text>
    <line x1="45" y1="172" x2="200" y2="172" stroke="{DIVIDER}"/>
    <text x="122" y="194" font-family="Inter, DejaVu Sans" font-size="9.5" font-weight="bold" fill="{BLUE}" text-anchor="middle">Next-Token Prediction</text>
    <text x="122" y="212" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Output: Base Foundation</text>
    <text x="122" y="227" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Model Weights</text>
    <text x="122" y="258" font-family="Inter, DejaVu Sans" font-size="8.8" fill="{NAVY}" text-anchor="middle">Cost: $10M–$500M+</text>

    <!-- Stage 2 -->
    <rect x="248" y="65" width="195" height="215" rx="7" fill="{LIGHT_BG}" stroke="{BLUE}" stroke-width="1.4"/>
    <rect x="248" y="65" width="195" height="34" rx="7" fill="{BLUE}"/>
    <text x="345" y="87" font-family="Inter, DejaVu Sans" font-size="11.5" font-weight="bold" fill="{WHITE}" text-anchor="middle">2. SFT &amp; Preference</text>
    <text x="345" y="122" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">Curated instruction pairs,</text>
    <text x="345" y="138" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">tool-calling traces &amp;</text>
    <text x="345" y="154" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">human/AI preference data</text>
    <line x1="268" y1="172" x2="423" y2="172" stroke="{DIVIDER}"/>
    <text x="345" y="194" font-family="Inter, DejaVu Sans" font-size="9.5" font-weight="bold" fill="{BLUE}" text-anchor="middle">RLHF / DPO Alignment</text>
    <text x="345" y="212" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Output: Instruction-</text>
    <text x="345" y="227" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Following Assistant</text>
    <text x="345" y="258" font-family="Inter, DejaVu Sans" font-size="8.8" fill="{NAVY}" text-anchor="middle">Focus: Safety &amp; Format</text>

    <!-- Stage 3 -->
    <rect x="471" y="65" width="195" height="215" rx="7" fill="{LIGHT_BG}" stroke="{TEAL}" stroke-width="1.4"/>
    <rect x="471" y="65" width="195" height="34" rx="7" fill="{TEAL}"/>
    <text x="568" y="87" font-family="Inter, DejaVu Sans" font-size="11.5" font-weight="bold" fill="{WHITE}" text-anchor="middle">3. Reasoning RL</text>
    <text x="568" y="122" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">Verifiable rewards on</text>
    <text x="568" y="138" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">mathematics, unit tests &amp;</text>
    <text x="568" y="154" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">agentic environments</text>
    <line x1="491" y1="172" x2="646" y2="172" stroke="{DIVIDER}"/>
    <text x="568" y="194" font-family="Inter, DejaVu Sans" font-size="9.5" font-weight="bold" fill="{TEAL}" text-anchor="middle">GRPO / Outcome RL</text>
    <text x="568" y="212" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Output: Self-Correcting</text>
    <text x="568" y="227" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Chain-of-Thought Model</text>
    <text x="568" y="258" font-family="Inter, DejaVu Sans" font-size="8.8" fill="{NAVY}" text-anchor="middle">2024–2026 Paradigm Shift</text>

    <!-- Stage 4 -->
    <rect x="694" y="65" width="201" height="215" rx="7" fill="{LIGHT_BG}" stroke="{GOLD}" stroke-width="1.4"/>
    <rect x="694" y="65" width="201" height="34" rx="7" fill="{GOLD}"/>
    <text x="794" y="87" font-family="Inter, DejaVu Sans" font-size="11.5" font-weight="bold" fill="{WHITE}" text-anchor="middle">4. Test-Time Inference</text>
    <text x="794" y="122" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">Adaptive thinking budget,</text>
    <text x="794" y="138" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">RAG retrieval, code exec</text>
    <text x="794" y="154" font-family="Inter, DejaVu Sans" font-size="10" fill="{TEXT}" text-anchor="middle">&amp; multi-step tool loops</text>
    <line x1="714" y1="172" x2="875" y2="172" stroke="{DIVIDER}"/>
    <text x="794" y="194" font-family="Inter, DejaVu Sans" font-size="9.5" font-weight="bold" fill="{GOLD}" text-anchor="middle">KV Cache + Prefix Cache</text>
    <text x="794" y="212" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Output: Verified Answers</text>
    <text x="794" y="227" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">&amp; Autonomous Actions</text>
    <text x="794" y="258" font-family="Inter, DejaVu Sans" font-size="8.8" fill="{NAVY}" text-anchor="middle">Billed per 1M Tokens</text>

    <line x1="220" y1="172" x2="244" y2="172" stroke="{NAVY}" stroke-width="2" marker-end="url(#arr3)"/>
    <line x1="443" y1="172" x2="467" y2="172" stroke="{NAVY}" stroke-width="2" marker-end="url(#arr3)"/>
    <line x1="666" y1="172" x2="690" y2="172" stroke="{NAVY}" stroke-width="2" marker-end="url(#arr3)"/>

    <text x="25" y="320" font-family="Inter, DejaVu Sans" font-size="9" font-style="italic" fill="{SUBTEXT}">Source: Original engineering workflow synthesised from InstructGPT [S06], OpenAI o1 [S09], DeepSeek-R1 [S18] and Stanford AI Index [S28].</text>
    </svg>'''
    render_svg_file(svg_f3, DIAGRAMS_DIR / "fig03_training_inference_workflow", width_px=2100)

    # Figure 4: Dense vs Sparse Mixture-of-Experts (MoE)
    svg_f4 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 360" width="920" height="360">
    <rect width="920" height="360" fill="{WHITE}"/>
    <text x="460" y="28" font-family="Inter, DejaVu Sans" font-size="16" font-weight="bold" fill="{NAVY}" text-anchor="middle">Figure 4: Dense Transformer vs. Sparse Mixture-of-Experts (MoE) Parameter Activation</text>
    <defs>
      <marker id="arr4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="{NAVY}"/>
      </marker>
    </defs>
    <!-- Dense Panel -->
    <rect x="30" y="55" width="405" height="260" rx="8" fill="{LIGHT_BG}" stroke="{DIVIDER}" stroke-width="1.2"/>
    <text x="232" y="80" font-family="Inter, DejaVu Sans" font-size="12.5" font-weight="bold" fill="{NAVY}" text-anchor="middle">Dense Architecture (e.g., Phi-4 14.7B, Command A 111B)</text>
    <rect x="145" y="255" width="175" height="34" rx="5" fill="{NAVY}"/>
    <text x="232" y="276" font-family="Inter, DejaVu Sans" font-size="10.5" fill="{WHITE}" text-anchor="middle">Input Token Representation</text>
    <rect x="75" y="140" width="315" height="82" rx="6" fill="{BLUE}"/>
    <text x="232" y="174" font-family="Inter, DejaVu Sans" font-size="12" font-weight="bold" fill="{WHITE}" text-anchor="middle">Single Monolithic FFN Matrix</text>
    <text x="232" y="195" font-family="Inter, DejaVu Sans" font-size="10" fill="#DCE8F8" text-anchor="middle">100% of Parameters Active for Every Token</text>
    <rect x="145" y="95" width="175" height="28" rx="5" fill="{WHITE}" stroke="{NAVY}" stroke-width="1.2"/>
    <text x="232" y="113" font-family="Inter, DejaVu Sans" font-size="10" fill="{NAVY}" text-anchor="middle">Higher FLOPs per Token</text>
    <line x1="232" y1="255" x2="232" y2="226" stroke="{NAVY}" stroke-width="1.8" marker-end="url(#arr4)"/>
    <line x1="232" y1="140" x2="232" y2="127" stroke="{NAVY}" stroke-width="1.8" marker-end="url(#arr4)"/>

    <!-- MoE Panel -->
    <rect x="465" y="55" width="425" height="260" rx="8" fill="{LIGHT_BG}" stroke="{DIVIDER}" stroke-width="1.2"/>
    <text x="677" y="80" font-family="Inter, DejaVu Sans" font-size="12.5" font-weight="bold" fill="{NAVY}" text-anchor="middle">Sparse MoE (e.g., DeepSeek-V3 671B / 37B Active)</text>
    <rect x="590" y="268" width="175" height="30" rx="5" fill="{NAVY}"/>
    <text x="677" y="287" font-family="Inter, DejaVu Sans" font-size="10.5" fill="{WHITE}" text-anchor="middle">Input Token Representation</text>

    <rect x="585" y="218" width="185" height="30" rx="5" fill="{GOLD}"/>
    <text x="677" y="237" font-family="Inter, DejaVu Sans" font-size="10.5" font-weight="bold" fill="{WHITE}" text-anchor="middle">Gating Router (Top-k Selection)</text>
    <line x1="677" y1="268" x2="677" y2="252" stroke="{NAVY}" stroke-width="1.6" marker-end="url(#arr4)"/>

    <!-- 6 Expert boxes, 2 active -->
    <rect x="485" y="138" width="56" height="52" rx="4" fill="{WHITE}" stroke="{DIVIDER}" stroke-width="1.2"/>
    <text x="513" y="168" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Exp 1</text>

    <rect x="550" y="138" width="56" height="52" rx="4" fill="{TEAL}"/>
    <text x="578" y="162" font-family="Inter, DejaVu Sans" font-size="9.5" font-weight="bold" fill="{WHITE}" text-anchor="middle">Exp 2</text>
    <text x="578" y="177" font-family="Inter, DejaVu Sans" font-size="8" fill="#D4F0F1" text-anchor="middle">ACTIVE</text>

    <rect x="615" y="138" width="56" height="52" rx="4" fill="{WHITE}" stroke="{DIVIDER}" stroke-width="1.2"/>
    <text x="643" y="168" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Exp 3</text>

    <rect x="680" y="138" width="56" height="52" rx="4" fill="{WHITE}" stroke="{DIVIDER}" stroke-width="1.2"/>
    <text x="708" y="168" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Exp 4</text>

    <rect x="745" y="138" width="56" height="52" rx="4" fill="{TEAL}"/>
    <text x="773" y="162" font-family="Inter, DejaVu Sans" font-size="9.5" font-weight="bold" fill="{WHITE}" text-anchor="middle">Exp 5</text>
    <text x="773" y="177" font-family="Inter, DejaVu Sans" font-size="8" fill="#D4F0F1" text-anchor="middle">ACTIVE</text>

    <rect x="810" y="138" width="60" height="52" rx="4" fill="{WHITE}" stroke="{DIVIDER}" stroke-width="1.2"/>
    <text x="840" y="168" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{SUBTEXT}" text-anchor="middle">Exp N</text>

    <line x1="640" y1="218" x2="578" y2="194" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arr4)"/>
    <line x1="715" y1="218" x2="773" y2="194" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arr4)"/>

    <rect x="550" y="95" width="255" height="28" rx="5" fill="{WHITE}" stroke="{TEAL}" stroke-width="1.3"/>
    <text x="677" y="113" font-family="Inter, DejaVu Sans" font-size="10" fill="{NAVY}" text-anchor="middle">Weighted Sum (5–15% Active Params / Token)</text>
    <line x1="578" y1="138" x2="640" y2="126" stroke="{TEAL}" stroke-width="1.5"/>
    <line x1="773" y1="138" x2="715" y2="126" stroke="{TEAL}" stroke-width="1.5"/>

    <text x="30" y="342" font-family="Inter, DejaVu Sans" font-size="9" font-style="italic" fill="{SUBTEXT}">Source: Original schematic referencing DeepSeek-V3 (671B/37B) [S17], Llama 4 Maverick (400B/17B) [S20] and Qwen3-235B-A22B [S21].</text>
    </svg>'''
    render_svg_file(svg_f4, DIAGRAMS_DIR / "fig04_dense_vs_moe", width_px=2100)

    # Figure 20: Data Centre Electrical Power Flow & PUE Diagram
    svg_f20 = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 350" width="920" height="350">
    <rect width="920" height="350" fill="{WHITE}"/>
    <text x="460" y="28" font-family="Inter, DejaVu Sans" font-size="16" font-weight="bold" fill="{NAVY}" text-anchor="middle">Figure 20: AI Data Centre Electrical Power Flow &amp; PUE Accounting (Hypothetical 50 MW IT Facility)</text>
    <defs>
      <marker id="arr20" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="{NAVY}"/>
      </marker>
    </defs>

    <!-- Grid Supply -->
    <rect x="25" y="110" width="150" height="90" rx="6" fill="{NAVY}"/>
    <text x="100" y="138" font-family="Inter, DejaVu Sans" font-size="11.5" font-weight="bold" fill="{WHITE}" text-anchor="middle">Utility Grid / PPA</text>
    <text x="100" y="158" font-family="Inter, DejaVu Sans" font-size="10" fill="#DCE8F8" text-anchor="middle">132 kV / 275 kV Intake</text>
    <text x="100" y="178" font-family="Inter, DejaVu Sans" font-size="10.5" font-weight="bold" fill="{GOLD}" text-anchor="middle">46.88 MW Avg</text>
    <text x="100" y="192" font-family="Inter, DejaVu Sans" font-size="8.5" fill="#B6C6D8" text-anchor="middle">(at 75% util, PUE 1.25)</text>

    <!-- Substation / UPS -->
    <rect x="215" y="110" width="165" height="90" rx="6" fill="{BLUE}"/>
    <text x="297" y="138" font-family="Inter, DejaVu Sans" font-size="11.5" font-weight="bold" fill="{WHITE}" text-anchor="middle">Transformers &amp; UPS</text>
    <text x="297" y="158" font-family="Inter, DejaVu Sans" font-size="10" fill="#DCE8F8" text-anchor="middle">Switchgear &amp; PDU</text>
    <text x="297" y="178" font-family="Inter, DejaVu Sans" font-size="9.5" fill="#FFDFA8" text-anchor="middle">Distribution Loss ~5–7%</text>

    <!-- IT Compute Hall -->
    <rect x="435" y="65" width="215" height="95" rx="6" fill="{TEAL}"/>
    <text x="542" y="93" font-family="Inter, DejaVu Sans" font-size="12" font-weight="bold" fill="{WHITE}" text-anchor="middle">IT Equipment Load (Compute)</text>
    <text x="542" y="113" font-family="Inter, DejaVu Sans" font-size="10" fill="#D4F0F1" text-anchor="middle">GPU/TPU Racks, Networking, Storage</text>
    <text x="542" y="134" font-family="Inter, DejaVu Sans" font-size="11" font-weight="bold" fill="{WHITE}" text-anchor="middle">37.50 MW Avg IT Load</text>
    <text x="542" y="150" font-family="Inter, DejaVu Sans" font-size="9" fill="#D4F0F1" text-anchor="middle">(50 MW Rated × 75% Utilisation)</text>

    <!-- Cooling & Facility Overhead -->
    <rect x="435" y="185" width="215" height="80" rx="6" fill="{LIGHT_BG}" stroke="{GOLD}" stroke-width="1.5"/>
    <text x="542" y="210" font-family="Inter, DejaVu Sans" font-size="11" font-weight="bold" fill="{NAVY}" text-anchor="middle">Cooling &amp; Facility Overhead</text>
    <text x="542" y="228" font-family="Inter, DejaVu Sans" font-size="9.5" fill="{TEXT}" text-anchor="middle">Direct-to-Chip Liquid / Chillers / Pumps</text>
    <text x="542" y="248" font-family="Inter, DejaVu Sans" font-size="10.5" font-weight="bold" fill="{GOLD}" text-anchor="middle">9.38 MW Overhead (20% of Total)</text>

    <!-- Equations Box -->
    <rect x="685" y="65" width="210" height="200" rx="6" fill="{LIGHT_BG}" stroke="{NAVY}" stroke-width="1.3"/>
    <text x="790" y="90" font-family="Inter, DejaVu Sans" font-size="11.5" font-weight="bold" fill="{NAVY}" text-anchor="middle">Engineering Equations</text>
    <line x1="702" y1="100" x2="878" y2="100" stroke="{DIVIDER}"/>
    <text x="790" y="122" font-family="DejaVu Sans Mono, monospace" font-size="9.5" fill="{TEXT}" text-anchor="middle">PUE = Total / IT Energy</text>
    <text x="790" y="140" font-family="DejaVu Sans Mono, monospace" font-size="9.5" fill="{BLUE}" text-anchor="middle">= 46.88 / 37.50 = 1.25</text>
    <line x1="702" y1="156" x2="878" y2="156" stroke="{DIVIDER}"/>
    <text x="790" y="178" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="{TEXT}" text-anchor="middle">Annual Energy (MWh)</text>
    <text x="790" y="196" font-family="DejaVu Sans Mono, monospace" font-size="9" fill="{TEXT}" text-anchor="middle">= 46.88 MW × 8,760 h</text>
    <text x="790" y="218" font-family="DejaVu Sans Mono, monospace" font-size="10.5" font-weight="bold" fill="{TEAL}" text-anchor="middle">= 410,625 MWh/yr</text>
    <text x="790" y="238" font-family="Inter, DejaVu Sans" font-size="9" fill="{SUBTEXT}" text-anchor="middle">(410.6 GWh ≈ 0.41 TWh/yr)</text>

    <line x1="175" y1="155" x2="211" y2="155" stroke="{NAVY}" stroke-width="2" marker-end="url(#arr20)"/>
    <line x1="380" y1="140" x2="431" y2="115" stroke="{NAVY}" stroke-width="2" marker-end="url(#arr20)"/>
    <line x1="380" y1="175" x2="431" y2="220" stroke="{GOLD}" stroke-width="2" marker-end="url(#arr20)"/>

    <text x="25" y="330" font-family="Inter, DejaVu Sans" font-size="9" font-style="italic" fill="{SUBTEXT}">Note: Illustrative hypothetical engineering model (50 MW IT capacity, 75% utilisation, PUE 1.25). Grid benchmarks per IEA Energy and AI [S40].</text>
    </svg>'''
    render_svg_file(svg_f20, DIAGRAMS_DIR / "fig20_datacentre_power_flow", width_px=2100)


# ============================================================================
# 18 DATA-DRIVEN PUBLICATION CHARTS (SVG + 300 DPI PNG)
# ============================================================================
def generate_data_charts() -> None:
    models = pd.read_csv(DATA_DIR / "models.csv", keep_default_na=False)
    benches = pd.read_csv(DATA_DIR / "benchmarks.csv")
    pricing = pd.read_csv(DATA_DIR / "pricing.csv", keep_default_na=False)
    hist = pd.read_csv(DATA_DIR / "historical_progress.csv", keep_default_na=False)
    hw = pd.read_csv(DATA_DIR / "hardware.csv", keep_default_na=False)
    cp = pd.read_csv(PROC_DIR / "cost_performance.csv")
    workloads = pd.read_csv(PROC_DIR / "workload_scenarios.csv")
    energy_s = pd.read_csv(CLEAN_DIR / "energy_series.csv")
    energy_sens = pd.read_csv(PROC_DIR / "datacentre_energy_sensitivity.csv")
    adoption = pd.read_csv(CLEAN_DIR / "industry_adoption.csv")
    regional = pd.read_csv(CLEAN_DIR / "regional_metrics.csv")
    future = pd.read_csv(PROC_DIR / "future_scenarios_2030.csv")

    # --- Figure 1: Major AI Milestones & Frontier Training Compute Scaling (2017-2026) ---
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    years = hist["year"].astype(int)
    flops = hist["training_flops_log10"].astype(float)
    ax.plot(years, flops, color=NAVY, linewidth=2.4, marker="o", markersize=7, markerfacecolor=TEAL, markeredgecolor=NAVY, zorder=4)
    ax.fill_between(years, 19.5, flops, color=BLUE, alpha=0.08)
    for x, y, lbl in zip(years, flops, hist["milestone"]):
        short_lbl = lbl.split("(")[0].split("&")[0].strip()
        if len(short_lbl) > 22:
            short_lbl = short_lbl[:21] + "…"
        offset = 0.35 if x % 2 == 0 else -0.55
        ax.annotate(short_lbl, (x, y), xytext=(0, 14 if offset > 0 else -20),
                    textcoords="offset points", ha="center", fontsize=7.8, color=TEXT,
                    arrowprops=dict(arrowstyle="-", color=DIVIDER, lw=0.7))
    ax.set_title("Figure 1: Frontier AI Milestones & Estimated Training Compute Trajectory (2017–2026)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Training Compute (log₁₀ FLOPs)")
    ax.set_ylim(19.5, 28.2)
    ax.set_xticks(years)
    ax.grid(True, axis="y")
    hist[["year", "milestone", "training_flops_log10"]].to_csv(CHART_DATA_DIR / "fig01_milestones_compute.csv", index=False)
    save_fig(fig, CHARTS_DIR / "fig01_milestones_compute", "Sources: Epoch AI Notable Models [S30], Vaswani et al. [S01], OpenAI [S04, S07], DeepMind [S05]. Cut-off: 26 Dec 2026.")

    # --- Figure 5: Global AI Model Landscape — Context Window & Release Year (Open vs Proprietary) ---
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    m_df = models.copy()
    m_df["year_f"] = pd.to_datetime(m_df["release_date"]).dt.year + (pd.to_datetime(m_df["release_date"]).dt.day_of_year / 365.0)
    m_df["ctx_k"] = pd.to_numeric(m_df["context_k"], errors="coerce")
    for ow, col, marker, lbl in [("No", NAVY, "o", "Proprietary Models"), ("Yes", TEAL, "D", "Open-Weight Models")]:
        sub = m_df[m_df["open_weight"] == ow]
        ax.scatter(sub["year_f"], sub["ctx_k"], c=col, marker=marker, s=58, alpha=0.85, edgecolors=WHITE, linewidth=0.6, label=lbl, zorder=4)
    # Annotate key points
    key_models = ["GPT-3 (Davinci)", "GPT-4 (8K)", "Gemini 1.5 Pro", "Llama 4 Scout", "GPT-4.1", "Claude Opus 5.6", "DeepSeek-V4 Pro", "GPT-6.3 Astra"]
    for _, r in m_df[m_df["model_name"].isin(key_models)].iterrows():
        ax.annotate(r["model_name"], (r["year_f"], r["ctx_k"]), xytext=(5, 4), textcoords="offset points", fontsize=7.6, color=TEXT)
    ax.set_yscale("log")
    ax.set_title("Figure 5: Global AI Model Release Timeline & Context Window Expansion (2020–2026)")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Maximum Context Window (Thousands of Tokens, Log Scale)")
    ax.set_xlim(2020.0, 2027.3)
    ax.grid(True, which="major", axis="both")
    ax.legend(loc="upper left")
    m_df[["model_name", "developer", "release_date", "context_k", "open_weight"]].to_csv(CHART_DATA_DIR / "fig05_model_landscape.csv", index=False)
    save_fig(fig, CHARTS_DIR / "fig05_model_landscape", "Sources: Official model cards from OpenAI, Anthropic, Google DeepMind, Meta, DeepSeek, Qwen, Mistral, xAI [S04–S27].")

    # --- Figure 6: Historical Benchmark Progression (MMLU, GPQA Diamond, SWE-bench Verified) ---
    fig, ax = plt.subplots(figsize=(9.5, 4.7))
    for col_name, label, color, marker in [
        ("mmlu_frontier_pct", "MMLU (5-shot Frontier)", NAVY, "o"),
        ("gpqa_frontier_pct", "GPQA Diamond (PhD Science)", BLUE, "s"),
        ("swebench_verified_pct", "SWE-bench Verified (GitHub Issues)", TEAL, "^"),
    ]:
        vals = pd.to_numeric(hist[col_name], errors="coerce")
        valid = vals.notna()
        ax.plot(hist.loc[valid, "year"].astype(int), vals[valid], color=color, marker=marker, linewidth=2.2, markersize=6.5, label=label)
        for x, y in zip(hist.loc[valid, "year"].astype(int), vals[valid]):
            ax.annotate(f"{y:.1f}%", (x, y), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=7.8, color=color, fontweight="bold")
    ax.axhline(95, color=GOLD, linestyle=":", linewidth=1.2, label="Near-Saturation Zone (≥95%)")
    ax.set_title("Figure 6: Historical Frontier Benchmark Progression & Saturation Trajectory (2020–2026)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Frontier Score (%)")
    ax.set_ylim(0, 108)
    ax.set_xlim(2019.7, 2026.5)
    ax.grid(True, axis="y")
    ax.legend(loc="lower right")
    hist[["year", "mmlu_frontier_pct", "gpqa_frontier_pct", "swebench_verified_pct"]].to_csv(CHART_DATA_DIR / "fig06_historical_benchmarks.csv", index=False)
    save_fig(fig, CHARTS_DIR / "fig06_historical_benchmarks", "Sources: Stanford AI Index [S28], SWE-bench [S33], Official Technical Reports [S07–S18]. Note: 2026 SWE-bench uses Mini-SWE-agent.")

    # --- Figure 7: Scientific Reasoning — GPQA Diamond ---
    gpqa = benches[benches["benchmark"] == "GPQA Diamond"].sort_values("score", ascending=True)
    fig, ax = plt.subplots(figsize=(9.2, 4.5))
    colors = [TEAL if m in ("DeepSeek-R1", "Llama 4 Scout") else (NAVY if s >= 90 else BLUE) for m, s in zip(gpqa["model_name"], gpqa["score"])]
    bars = ax.barh(gpqa["model_name"], gpqa["score"], color=colors, height=0.62)
    for b, val in zip(bars, gpqa["score"]):
        ax.text(val + 1.0, b.get_y() + b.get_height() / 2, f"{val:.1f}%", va="center", fontsize=8.8, fontweight="bold", color=TEXT)
    ax.set_xlim(0, 107)
    ax.set_xlabel("GPQA Diamond Accuracy (%, pass@1, Tool-Free)")
    ax.set_title("Figure 7: Scientific Reasoning — GPQA Diamond Performance Comparison")
    ax.grid(True, axis="x")
    handles = [
        mpatches.Patch(color=NAVY, label="Proprietary Frontier (≥90%)"),
        mpatches.Patch(color=BLUE, label="Proprietary Earlier / Mid-Tier"),
        mpatches.Patch(color=TEAL, label="Open-Weight Models"),
    ]
    ax.legend(handles=handles, loc="lower right")
    gpqa[["model_name", "score", "eval_date", "source_id"]].to_csv(CHART_DATA_DIR / "fig07_gpqa_diamond.csv", index=False)
    save_fig(fig, CHARTS_DIR / "fig07_gpqa_diamond", "Sources: Independent evaluations & developer model cards [S08, S12, S13, S16, S18, S20, S23]. Tool-free pass@1.")

    # --- Figure 8: General Reasoning — Humanity's Last Exam & ARC-AGI-2 (2-panel) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.3))
    hle = benches[benches["benchmark"] == "Humanity's Last Exam"].sort_values("score", ascending=True)
    b1 = ax1.barh(hle["model_name"], hle["score"], color=[BLUE, TEAL, NAVY], height=0.52)
    for b, v in zip(b1, hle["score"]):
        ax1.text(v + 1.2, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8.8, fontweight="bold", color=TEXT)
    ax1.set_xlim(0, 70)
    ax1.set_xlabel("Accuracy (%)")
    ax1.set_title("A. Humanity's Last Exam (Full Multimodal)")
    ax1.grid(True, axis="x")

    arc = benches[benches["benchmark"] == "ARC-AGI-2"].sort_values("score", ascending=True)
    b2 = ax2.barh(arc["model_name"], arc["score"], color=[SLATE, BLUE, NAVY], height=0.52)
    for b, v in zip(b2, arc["score"]):
        ax2.text(v + 1.5, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8.8, fontweight="bold", color=TEXT)
    ax2.set_xlim(0, 112)
    ax2.set_xlabel("Accuracy (%)")
    ax2.set_title("B. ARC-AGI-2 (Public Evaluation)")
    ax2.grid(True, axis="x")
    fig.suptitle("Figure 8: Frontier General & Abstract Reasoning — Un-Saturated vs. Rapidly Scaling Suites", fontsize=12.5, fontweight="bold", color=NAVY, y=1.01)
    save_fig(fig, CHARTS_DIR / "fig08_reasoning_hle_arc", "Sources: CAIS / Scale AI Humanity's Last Exam [S35]; ARC Prize Foundation ARC-AGI-2 [S34]. Observed up to Dec 2026.")

    # --- Figure 9: Mathematics Benchmarks (Protocol-Separated) ---
    math_b = benches[benches["category"] == "Mathematics"].copy()
    math_b["label"] = math_b["model_name"] + "\n(" + math_b["benchmark"] + ")"
    math_b = math_b.sort_values("score", ascending=True)
    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    cols_m = [GOLD if "Tool-Assisted" in str(v) or t.startswith("Yes") else (TEAL if "DeepSeek" in m or "Kimi" in m else NAVY)
              for v, t, m in zip(math_b["version"], math_b["tools_used"], math_b["model_name"])]
    bars = ax.barh(math_b["label"], math_b["score"], color=cols_m, height=0.6)
    for b, v in zip(bars, math_b["score"]):
        ax.text(v + 0.8, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8.5, fontweight="bold", color=TEXT)
    ax.set_xlim(0, 112)
    ax.set_xlabel("Accuracy (%) — Separate Protocols Explicitly Colour-Coded")
    ax.set_title("Figure 9: Competition Mathematics Benchmarks (AIME 2024/2025 & MATH-500)")
    ax.grid(True, axis="x")
    ax.legend(handles=[
        mpatches.Patch(color=NAVY, label="Proprietary (Tool-Free)"),
        mpatches.Patch(color=TEAL, label="Open-Weight (Tool-Free)"),
        mpatches.Patch(color=GOLD, label="Tool-Assisted (Python Interpreter)"),
    ], loc="lower right")
    save_fig(fig, CHARTS_DIR / "fig09_mathematics_benchmarks", "Sources: OpenAI [S09, S11, S12], DeepSeek [S18], Moonshot [S27], xAI [S23]. Tool-assisted scores not directly comparable.")

    # --- Figure 10: Software Engineering — SWE-bench Verified (Protocol-Separated 2-panel) ---
    swe = benches[benches["benchmark"] == "SWE-bench Verified"].copy()
    swe_std = swe[swe["version"] == "v1.0"].sort_values("score", ascending=True)
    swe_mini = swe[swe["version"] != "v1.0"].sort_values("score", ascending=True)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6))
    b1 = ax1.barh(swe_std["model_name"], swe_std["score"], color=BLUE, height=0.58)
    for b, v in zip(b1, swe_std["score"]):
        ax1.text(v + 1.0, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8.5, fontweight="bold", color=TEXT)
    ax1.set_xlim(0, 92)
    ax1.set_xlabel("Resolved (%)")
    ax1.set_title("A. Standard Scaffold (2024–2025)")
    ax1.grid(True, axis="x")

    cols_s2 = [TEAL if "DeepSeek" in m else NAVY for m in swe_mini["model_name"]]
    b2 = ax2.barh(swe_mini["model_name"], swe_mini["score"], color=cols_s2, height=0.52)
    for b, v in zip(b2, swe_mini["score"]):
        ax2.text(v + 0.6, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8.5, fontweight="bold", color=TEXT)
    ax2.set_xlim(85, 102)
    ax2.set_xlabel("Resolved (%) — Note Truncated Axis (85–102%)")
    ax2.set_title("B. Mini-SWE-agent Harness (2026)")
    ax2.grid(True, axis="x")
    fig.suptitle("Figure 10: Software Engineering — SWE-bench Verified (Separated by Evaluation Scaffold)", fontsize=12.5, fontweight="bold", color=NAVY, y=1.01)
    save_fig(fig, CHARTS_DIR / "fig10_swebench_verified", "Sources: SWE-bench Official Leaderboard & Independent Vals Evaluations [S10, S13, S15, S16, S33]. Teal = Open-Weight.")

    # --- Figure 11: Multimodal (MMMU-Pro) & Agentic (OSWorld-Verified) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.2))
    mm = benches[benches["benchmark"] == "MMMU-Pro"].sort_values("score", ascending=True)
    b1 = ax1.barh(mm["model_name"], mm["score"], color=[BLUE, TEAL, NAVY], height=0.5)
    for b, v in zip(b1, mm["score"]):
        ax1.text(v + 0.8, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8.8, fontweight="bold", color=TEXT)
    ax1.set_xlim(0, 100)
    ax1.set_xlabel("Accuracy (%)")
    ax1.set_title("A. MMMU-Pro (10-Option Vision)")
    ax1.grid(True, axis="x")

    osw = benches[benches["benchmark"] == "OSWorld-Verified"].sort_values("score", ascending=True)
    b2 = ax2.barh(osw["model_name"], osw["score"], color=[BLUE, NAVY], height=0.45)
    ax2.axvline(72.0, color=GOLD, linestyle="--", linewidth=1.6, label="Early Human Baseline (~72%)")
    for b, v in zip(b2, osw["score"]):
        ax2.text(v + 1.0, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8.8, fontweight="bold", color=TEXT)
    ax2.set_xlim(0, 100)
    ax2.set_xlabel("Task Success (%)")
    ax2.set_title("B. OSWorld-Verified (Computer Use)")
    ax2.legend(loc="lower right", fontsize=8)
    ax2.grid(True, axis="x")
    fig.suptitle("Figure 11: Multimodal Understanding & Autonomous Computer-Use Benchmarks (2026)", fontsize=12.5, fontweight="bold", color=NAVY, y=1.01)
    save_fig(fig, CHARTS_DIR / "fig11_multimodal_agentic", "Sources: Independent MMMU-Pro evaluations [S12, S16, S27]; XLang Lab OSWorld-Verified [S36].")

    # --- Figure 12: Factual Reliability (SimpleQA Verified) & Human Preference (LMArena Elo) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.5))
    sqa = benches[benches["benchmark"] == "SimpleQA Verified"].sort_values("score", ascending=True)
    b1 = ax1.barh(sqa["model_name"], sqa["score"], color=[BLUE, TEAL, NAVY], height=0.5)
    for b, v in zip(b1, sqa["score"]):
        ax1.text(v + 1.0, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=8.8, fontweight="bold", color=TEXT)
    ax1.set_xlim(0, 108)
    ax1.set_xlabel("Factual Accuracy (%)")
    ax1.set_title("A. SimpleQA Verified (Epoch AI)")
    ax1.grid(True, axis="x")

    elo = benches[benches["benchmark"] == "LMArena Chatbot Arena"].sort_values("score", ascending=True)
    cols_e = [TEAL if "DeepSeek" in m else NAVY for m in elo["model_name"]]
    b2 = ax2.barh(elo["model_name"], elo["score"], color=cols_e, height=0.6)
    for b, v in zip(b2, elo["score"]):
        ax2.text(v + 4, b.get_y() + b.get_height() / 2, f"{int(v)}", va="center", fontsize=8.5, fontweight="bold", color=TEXT)
    ax2.set_xlim(1320, 1580)
    ax2.set_xlabel("Bradley-Terry Elo (Note Axis Starts at 1,320)")
    ax2.set_title("B. LMArena Human Preference Elo")
    ax2.grid(True, axis="x")
    fig.suptitle("Figure 12: Factual Reliability & Crowdsourced Human Preference Standings", fontsize=12.5, fontweight="bold", color=NAVY, y=1.01)
    save_fig(fig, CHARTS_DIR / "fig12_reliability_lmarena", "Sources: Epoch AI SimpleQA Verified [S30]; LMSYS / LMArena Chatbot Arena Leaderboard [S32]. Teal = Open-Weight.")

    # --- Figure 13: Multi-Category Performance Heatmap (Explicit N/V Masking) ---
    comp = pd.read_csv(PROC_DIR / "composite_index.csv")
    cat_cols = ["general_reasoning", "software_engineering", "mathematics", "scientific_reasoning",
                "multimodal_understanding", "agentic_capabilities", "long_context", "factual_reliability"]
    cat_labels = ["General\nReasoning", "Software\nEng.", "Math", "Science\n(GPQA)", "Multimodal", "Agentic\n(OSWorld)", "Long\nContext", "Factuality\n(SimpleQA)"]
    mat = np.full((len(comp), len(cat_cols)), np.nan)
    for i, (_, r) in enumerate(comp.iterrows()):
        for j, c in enumerate(cat_cols):
            try:
                mat[i, j] = float(r[c])
            except (ValueError, TypeError):
                mat[i, j] = np.nan

    fig, ax = plt.subplots(figsize=(10.2, 4.8))
    cmap = plt.cm.YlGnBu.copy()
    cmap.set_bad(color=LIGHT_BG)
    im = ax.imshow(mat, cmap=cmap, vmin=40, vmax=100, aspect="auto")
    ax.set_xticks(range(len(cat_cols)))
    ax.set_xticklabels(cat_labels, fontsize=8.8)
    ax.set_yticks(range(len(comp)))
    ax.set_yticklabels(comp["model_name"], fontsize=9, fontweight="bold", color=NAVY)
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            if np.isnan(mat[i, j]):
                ax.text(j, i, "N/V", ha="center", va="center", color=SUBTEXT, fontsize=8.2, style="italic")
            else:
                txt_col = WHITE if mat[i, j] > 76 else TEXT
                ax.text(j, i, f"{mat[i, j]:.1f}%", ha="center", va="center", color=txt_col, fontsize=8.5, fontweight="bold")
    cbar = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02)
    cbar.set_label("Verified Category Score (%)", fontsize=8.8)
    ax.set_title("Figure 13: Frontier AI Model Multi-Domain Performance Matrix (Missing Scores Marked N/V)")
    save_fig(fig, CHARTS_DIR / "fig13_performance_heatmap", "Sources: Aggregated verified benchmark observations [S12–S36]. N/V = Not independently verified under compatible protocol.")

    # --- Figure 14: Current API Token Pricing (Input vs Output, USD per 1M) ---
    cur_p = pricing[pricing["status"].isin(["Current", "Active"])].copy()
    cur_p = cur_p.sort_values("blended_usd_1m", ascending=True).tail(16)
    fig, ax = plt.subplots(figsize=(10.0, 5.4))
    y = np.arange(len(cur_p))
    h = 0.36
    ax.barh(y - h / 2, cur_p["input_usd_1m"], height=h, color=BLUE, label="Input Price (USD / 1M tokens)")
    ax.barh(y + h / 2, cur_p["output_usd_1m"], height=h, color=NAVY, label="Output Price (USD / 1M tokens)")
    ax.set_xscale("log")
    ax.set_yticks(y)
    ax.set_yticklabels(cur_p["model_name"], fontsize=8.6)
    ax.set_xlabel("API Token Price (USD per 1 Million Tokens, Logarithmic Scale)")
    ax.set_title("Figure 14: Current Commercial & Hosted Open-Weight API Pricing (December 2026)")
    ax.grid(True, which="major", axis="x")
    ax.legend(loc="lower right")
    cur_p[["model_name", "input_usd_1m", "output_usd_1m", "blended_usd_1m"]].to_csv(CHART_DATA_DIR / "fig14_api_pricing.csv", index=False)
    save_fig(fig, CHARTS_DIR / "fig14_api_pricing", "Sources: Official provider API pricing schedules [S08–S26]. Reasoning models bill internal thinking tokens at output rate.")

    # --- Figure 15: Historical API Price Collapse (2023-2026) ---
    fig, ax = plt.subplots(figsize=(9.5, 4.4))
    p_hist = pd.DataFrame([
        ("2023-03", "GPT-4 (2023)", 30.00, 60.00),
        ("2023-11", "GPT-4 Turbo", 10.00, 30.00),
        ("2024-05", "GPT-4o (Launch)", 5.00, 15.00),
        ("2024-10", "GPT-4o (Cut)", 2.50, 10.00),
        ("2025-01", "DeepSeek-R1", 0.55, 2.19),
        ("2025-08", "GPT-5", 1.25, 10.00),
        ("2026-10", "DeepSeek V4.1 Flash", 0.20, 0.80),
        ("2026-12", "Claude Sonnet 5.6", 2.00, 10.00),
    ], columns=["date", "label", "in_usd", "out_usd"])
    x = np.arange(len(p_hist))
    ax.plot(x, p_hist["in_usd"], marker="o", color=TEAL, linewidth=2.2, label="Input Price (USD / 1M)")
    ax.plot(x, p_hist["out_usd"], marker="s", color=NAVY, linewidth=2.2, label="Output Price (USD / 1M)")
    for i, (vi, vo) in enumerate(zip(p_hist["in_usd"], p_hist["out_usd"])):
        ax.annotate(f"${vi:.2f}", (i, vi), xytext=(0, -14), textcoords="offset points", ha="center", fontsize=7.8, color=TEAL, fontweight="bold")
        ax.annotate(f"${vo:.2f}", (i, vo), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=7.8, color=NAVY, fontweight="bold")
    ax.set_yscale("log")
    ax.set_ylim(0.08, 120)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{l}\n({d})" for l, d in zip(p_hist["label"], p_hist["date"])], fontsize=8.0)
    ax.set_ylabel("API Price (USD / 1M Tokens, Log Scale)")
    ax.set_title("Figure 15: Frontier & High-Efficiency API Token Price Trajectory (2023–2026)")
    ax.grid(True, axis="y")
    ax.legend(loc="upper right")
    save_fig(fig, CHARTS_DIR / "fig15_historical_price_collapse", "Sources: OpenAI [S07–S12], Anthropic [S14], DeepSeek [S18, S19], Stanford AI Index [S28].")

    # --- Figure 16: Cost-Performance Pareto Frontier Scatter Plot ---
    fig, ax = plt.subplots(figsize=(9.5, 4.9))
    for ow, col, mk, lbl in [("No", NAVY, "o", "Proprietary Models"), ("Yes", TEAL, "D", "Open-Weight Models")]:
        sub = cp[cp["open_weight"] == ow]
        ax.scatter(sub["blended_usd_1m"], sub["aa_index"], c=col, marker=mk, s=75, edgecolors=WHITE, linewidth=0.8, label=lbl, zorder=4)
    pareto_df = cp[cp["is_pareto_optimal"]].sort_values("blended_usd_1m")
    ax.plot(pareto_df["blended_usd_1m"], pareto_df["aa_index"], color=GOLD, linestyle="--", linewidth=2.0, label="Cost–Performance Pareto Frontier", zorder=3)
    offsets = {
        "Grok 4.6": (-46, -15),
        "GPT-5": (6, -13),
        "Qwen3.8-Max": (8, 4),
        "Claude Sonnet 5.6": (6, -13),
        "DeepSeek-V4 Pro": (-18, 8),
        "Gemini 3 Flash": (6, -12),
    }
    for _, r in cp.iterrows():
        dx, dy = offsets.get(r["model_name"], (6, 6))
        ax.annotate(r["model_name"], (r["blended_usd_1m"], r["aa_index"]), xytext=(dx, dy), textcoords="offset points", fontsize=8.0, color=TEXT)
    ax.set_xscale("log")
    ax.set_xlim(0.2, 14)
    ax.set_ylim(44, 68)
    ax.set_xlabel("Blended API Price (USD / 1M Tokens, 3:1 Input:Output Ratio, Log Scale)")
    ax.set_ylabel("Artificial Analysis Intelligence Index v5.1")
    ax.set_title("Figure 16: Intelligence vs. Inference Cost — Cost–Performance Pareto Frontier (Dec 2026)")
    ax.grid(True, which="major")
    ax.legend(loc="lower right")
    cp[["model_name", "blended_usd_1m", "aa_index", "is_pareto_optimal"]].to_csv(CHART_DATA_DIR / "fig16_pareto_frontier.csv", index=False)
    save_fig(fig, CHARTS_DIR / "fig16_pareto_frontier", "Sources: Artificial Analysis Intelligence Index v5.1 [S31] paired with verified Dec 2026 API pricing [S12–S23].")

    # --- Figure 17: Inference Speed (Tokens/sec) vs Capability ---
    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    for ow, col, mk, lbl in [("No", BLUE, "o", "Proprietary"), ("Yes", TEAL, "D", "Open-Weight")]:
        sub = cp[cp["open_weight"] == ow]
        ax.scatter(sub["throughput_tps"], sub["aa_index"], c=col, marker=mk, s=80, edgecolors=WHITE, linewidth=0.8, label=lbl, zorder=4)
    for _, r in cp.iterrows():
        ax.annotate(r["model_name"], (r["throughput_tps"], r["aa_index"]), xytext=(5, 4), textcoords="offset points", fontsize=8.0, color=TEXT)
    ax.set_xlabel("Output Generation Throughput (Tokens per Second)")
    ax.set_ylabel("Artificial Analysis Intelligence Index v5.1")
    ax.set_title("Figure 17: Inference Throughput vs. Intelligence Index Across Frontier Endpoints")
    ax.set_xlim(45, 330)
    ax.set_ylim(44, 68)
    ax.grid(True)
    ax.legend(loc="upper right")
    save_fig(fig, CHARTS_DIR / "fig17_speed_vs_capability", "Sources: Artificial Analysis independent endpoint measurements [S31]. Observed December 2026.")

    # --- Figure 18: Monthly Cost by Illustrative Workload Scenario (USD & MYR) ---
    fig, ax = plt.subplots(figsize=(10.0, 4.8))
    focus_models = ["DeepSeek-V4.1 Flash", "Gemini 3 Flash", "DeepSeek-V4 Pro", "Claude Sonnet 5.6", "GPT-6.3 Astra", "Claude Opus 5.6"]
    sc_sub = workloads[(workloads["scenario_key"] == "coding_agent") & (workloads["model_name"].isin(focus_models))].sort_values("monthly_usd_standard")
    x = np.arange(len(sc_sub))
    w = 0.36
    b1 = ax.bar(x - w / 2, sc_sub["monthly_usd_standard"], width=w, color=NAVY, label="Standard Uncached (USD/mo)")
    b2 = ax.bar(x + w / 2, sc_sub["monthly_usd_cached"], width=w, color=TEAL, label="With 60% Prompt Caching (USD/mo)")
    for b, usd, myr in zip(b1, sc_sub["monthly_usd_standard"], sc_sub["monthly_myr_standard"]):
        ax.text(b.get_x() + b.get_width() / 2, usd + 8, f"${usd:,.0f}\n(RM {myr:,.0f})", ha="center", va="bottom", fontsize=7.6, color=NAVY, fontweight="bold")
    for b, usd in zip(b2, sc_sub["monthly_usd_cached"]):
        ax.text(b.get_x() + b.get_width() / 2, usd + 8, f"${usd:,.0f}", ha="center", va="bottom", fontsize=7.6, color=TEAL, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(sc_sub["model_name"], fontsize=8.8)
    ax.set_ylabel("Monthly API Spend (USD) — MYR Equivalent Annotated")
    ax.set_ylim(0, max(sc_sub["monthly_usd_standard"]) * 1.25)
    ax.set_title("Figure 18: Illustrative Scenario C (Autonomous Coding Agent: 50M In / 10M Out Tokens/Month)")
    ax.grid(True, axis="y")
    ax.legend(loc="upper left")
    save_fig(fig, CHARTS_DIR / "fig18_workload_costs", "Sources: Calculated from verified API pricing [S12–S19] & BNM USD/MYR = 4.1515 (24 Dec 2026) [S43]. Illustrative workload.")

    # --- Figure 19: AI Accelerator Hardware Comparison (FP8 TFLOPS & HBM Capacity) ---
    hw_num = hw.copy()
    hw_num["fp8"] = pd.to_numeric(hw_num["fp8_tflops_dense"], errors="coerce")
    hw_num["hbm"] = pd.to_numeric(hw_num["hbm_gb"], errors="coerce")
    hw_plot = hw_num.dropna(subset=["fp8"]).sort_values("fp8", ascending=True)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6))
    v_cols = [NAVY if v == "NVIDIA" else (CORAL if v == "AMD" else TEAL) for v in hw_plot["vendor"]]
    b1 = ax1.barh(hw_plot["accelerator"], hw_plot["fp8"], color=v_cols, height=0.6)
    for b, v in zip(b1, hw_plot["fp8"]):
        ax1.text(v + 80, b.get_y() + b.get_height() / 2, f"{int(v):,}", va="center", fontsize=8.3, fontweight="bold", color=TEXT)
    ax1.set_xlim(0, 6100)
    ax1.set_xlabel("Dense Peak FP8 Compute (TFLOPS)")
    ax1.set_title("A. Peak Dense FP8 Throughput")
    ax1.grid(True, axis="x")

    b2 = ax2.barh(hw_plot["accelerator"], hw_plot["hbm"], color=v_cols, height=0.6)
    for b, v, bw in zip(b2, hw_plot["hbm"], hw_plot["bandwidth_tbs"]):
        ax2.text(v + 5, b.get_y() + b.get_height() / 2, f"{int(v)} GB ({bw} TB/s)", va="center", fontsize=8.0, color=TEXT)
    ax2.set_xlim(0, 395)
    ax2.set_xlabel("HBM Capacity (GB) & Memory Bandwidth (TB/s)")
    ax2.set_title("B. HBM Memory Capacity & Bandwidth")
    ax2.set_yticklabels([])
    ax2.grid(True, axis="x")
    ax2.legend(handles=[
        mpatches.Patch(color=NAVY, label="NVIDIA"),
        mpatches.Patch(color=CORAL, label="AMD Instinct"),
        mpatches.Patch(color=TEAL, label="Google Cloud TPU"),
    ], loc="lower right")
    fig.suptitle("Figure 19: Enterprise AI Accelerator Specifications — Compute, Memory & Bandwidth", fontsize=12.5, fontweight="bold", color=NAVY, y=1.01)
    save_fig(fig, CHARTS_DIR / "fig19_hardware_comparison", "Sources: Official datasheets from NVIDIA [S37], AMD [S38] and Google Cloud [S39]. Dense peak values without 2:4 sparsity.")

    # --- Figure 21: Global Data Centre Electricity Demand (IEA) & 50 MW PUE Sensitivity ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.5))
    obs = energy_s[energy_s["year"] <= 2026]
    proj = energy_s[energy_s["year"] >= 2026]
    ax1.plot(obs["year"], obs["global_dc_twh"], color=NAVY, marker="o", linewidth=2.3, label="Observed / IEA Estimate (2020–2026)")
    ax1.plot(proj["year"], proj["global_dc_twh"], color=TEAL, marker="s", linestyle="--", linewidth=2.3, label="IEA Base Case Projection (2027–2030)")
    ax1.fill_between(proj["year"], proj["global_dc_twh"] * 0.90, proj["global_dc_twh"] * 1.12, color=TEAL, alpha=0.12, label="Projection Uncertainty Band")
    for yr, val in [(2024, 415), (2026, 555), (2030, 945)]:
        ax1.annotate(f"{val} TWh", (yr, val), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=8.3, fontweight="bold", color=NAVY)
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Global Electricity Demand (TWh/year)")
    ax1.set_title("A. Global Data Centre Electricity (IEA)")
    ax1.set_ylim(0, 1180)
    ax1.grid(True, axis="y")
    ax1.legend(loc="upper left", fontsize=7.8)

    for pue, col in [(1.10, TEAL), (1.25, BLUE), (1.40, GOLD), (1.55, CORAL)]:
        sub = energy_sens[energy_sens["pue"] == pue]
        ax2.plot(sub["utilisation_factor"] * 100, sub["annual_energy_gwh"], marker="o", linewidth=2.0, color=col, label=f"PUE = {pue:.2f}")
    ax2.set_xlabel("Average IT Capacity Utilisation (%)")
    ax2.set_ylabel("Annual Facility Energy (GWh/year)")
    ax2.set_title("B. Hypothetical 50 MW IT Facility Sensitivity")
    ax2.grid(True)
    ax2.legend(loc="upper left", fontsize=8.0)
    fig.suptitle("Figure 21: Global Data Centre Electricity Trajectory & Facility-Level PUE Sensitivity", fontsize=12.5, fontweight="bold", color=NAVY, y=1.01)
    save_fig(fig, CHARTS_DIR / "fig21_energy_demand_sensitivity", "Sources: IEA Energy and AI [S40] (Panel A); Programmatic engineering model (Panel B, hypothetical 50 MW IT load).")

    # --- Figure 22: Industry AI Adoption & 2027-2030 Scenario Trajectories ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6))
    ad_s = adoption.sort_values("adoption_pct_mid", ascending=True)
    bars = ax1.barh(ad_s["sector"], ad_s["adoption_pct_mid"], color=BLUE, height=0.6)
    ax1.errorbar(ad_s["adoption_pct_mid"], range(len(ad_s)),
                 xerr=[ad_s["adoption_pct_mid"] - ad_s["low_pct"], ad_s["high_pct"] - ad_s["adoption_pct_mid"]],
                 fmt="none", ecolor=NAVY, elinewidth=1.4, capsize=3)
    for b, v in zip(bars, ad_s["adoption_pct_mid"]):
        ax1.text(v + 3.0, b.get_y() + b.get_height() / 2, f"{v:.0f}%", va="center", fontsize=8.2, fontweight="bold", color=TEXT)
    ax1.set_xlim(0, 108)
    ax1.set_xlabel("Organisational Adoption Rate (%)")
    ax1.set_title("A. Global AI Adoption by Industry Sector")
    ax1.grid(True, axis="x")

    ax2.plot(future["year"], future["conservative_dc_twh"], linestyle=":", marker="o", color=SLATE, linewidth=2.0, label="Conservative (780 TWh by 2030)")
    ax2.plot(future["year"], future["moderate_dc_twh"], linestyle="--", marker="s", color=BLUE, linewidth=2.2, label="Moderate / IEA Base (945 TWh)")
    ax2.plot(future["year"], future["accelerated_dc_twh"], linestyle="-.", marker="^", color=CORAL, linewidth=2.2, label="Accelerated (1,360 TWh)")
    ax2.fill_between(future["year"], future["conservative_dc_twh"], future["accelerated_dc_twh"], color=BLUE, alpha=0.08)
    ax2.set_xticks(future["year"])
    ax2.set_xlabel("Forecast Year (2026–2030)")
    ax2.set_ylabel("Global Data Centre Electricity (TWh/yr)")
    ax2.set_title("B. 2027–2030 Illustrative Energy Scenarios")
    ax2.grid(True, axis="y")
    ax2.legend(loc="upper left", fontsize=8.0)
    fig.suptitle("Figure 22: Industrial AI Adoption & Alternative Global Energy Scenarios to 2030", fontsize=12.5, fontweight="bold", color=NAVY, y=1.01)
    save_fig(fig, CHARTS_DIR / "fig22_adoption_and_scenarios", "Sources: McKinsey Global Survey [S41] (Panel A); IEA Base Case [S40] & illustrative scenario bounds (Panel B).")


def main() -> None:
    CHART_DATA_DIR.mkdir(parents=True, exist_ok=True)
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    DIAGRAMS_DIR.mkdir(parents=True, exist_ok=True)
    ILLUS_DIR.mkdir(parents=True, exist_ok=True)

    generate_cover_artwork()
    generate_diagrams()
    generate_data_charts()

    n_charts = len(list(CHARTS_DIR.glob("*.png")))
    n_diags = len(list(DIAGRAMS_DIR.glob("*.png")))
    n_illus = len(list(ILLUS_DIR.glob("*.png")))
    print(f"[generate_charts] Generated {n_charts} charts, {n_diags} vector diagrams, and {n_illus} cover artwork (SVG + 300 DPI PNG).")


if __name__ == "__main__":
    main()
