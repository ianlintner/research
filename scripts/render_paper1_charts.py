#!/usr/bin/env python3
"""Render editorial archival-paper figures for Paper 01 from model_outputs.json."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

PAPER_DIR = (
    Path(__file__).resolve().parent.parent
    / "papers"
    / "2026-12-09-crypto-break-risk-assessment"
)
DATA_PATH = PAPER_DIR / "data" / "model_outputs.json"
FIG_DIR = PAPER_DIR / "figures"


def main() -> int:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    actors = data["actors"]
    actor_keys = list(actors.keys())
    # Rank by Tier-2 2027 median descending to match master table
    actor_keys.sort(key=lambda k: actors[k]["stats"]["tier2_t1"]["p50"], reverse=True)

    plt.rcParams.update(
        {
            "figure.facecolor": "#faf9f6",
            "axes.facecolor": "#faf9f6",
            "axes.edgecolor": "#b8b2a6",
            "axes.linewidth": 0.8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.labelcolor": "#191817",
            "xtick.color": "#4a4741",
            "ytick.color": "#191817",
            "text.color": "#191817",
            "grid.color": "#e2ddd4",
            "font.family": "DejaVu Serif",
            "font.size": 9.5,
        }
    )

    # Figure 1: Side-by-side Forest Plot (Tier 1 Path vs Tier 2 Operational)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 6.8), sharey=True)
    y_pos = np.arange(len(actor_keys))[::-1]
    labels = [actors[k]["label"] for k in actor_keys]

    for i, ak in enumerate(actor_keys):
        y = y_pos[i]
        s0 = actors[ak]["stats"]["tier1_t0"]
        s2 = actors[ak]["stats"]["tier1_t2"]
        ax1.plot([s0["p10"] * 100, s0["p90"] * 100], [y + 0.14, y + 0.14], color="#1d4e89", lw=2.4, alpha=0.85)
        ax1.scatter([s0["p50"] * 100], [y + 0.14], color="#1d4e89", s=46, zorder=5, label="Dec 2026 (Today)" if i == 0 else "")
        ax1.plot([s2["p10"] * 100, s2["p90"] * 100], [y - 0.14, y - 0.14], color="#7a5c8a", lw=2.0, alpha=0.8)
        ax1.scatter([s2["p50"] * 100], [y - 0.14], color="#faf9f6", edgecolor="#7a5c8a", linewidth=1.6, s=44, marker="D", zorder=5, label="By 2030" if i == 0 else "")
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(labels, fontsize=9.5)
    ax1.set_xlim(-3, 103)
    ax1.set_xticks([0, 20, 40, 60, 80, 100])
    ax1.set_xlabel("Probability (%) — Median & P10–P90 (80% CrI)")
    ax1.set_title("Tier 1: Non-Public Math / Algorithmic Path\n(ECC-256 Weakening, Pre-Operational)", fontsize=10.5, pad=10)
    ax1.grid(axis="x", linestyle=":", linewidth=0.8)
    ax1.legend(loc="lower right", frameon=True, facecolor="#faf9f6", edgecolor="#e2ddd4", fontsize=8.5)

    for i, ak in enumerate(actor_keys):
        y = y_pos[i]
        s0 = actors[ak]["stats"]["tier2_t0"]
        s1 = actors[ak]["stats"]["tier2_t1"]
        s2 = actors[ak]["stats"]["tier2_t2"]
        ax2.plot([s0["p10"] * 100, s0["p90"] * 100], [y + 0.22, y + 0.22], color="#9e2a2b", lw=2.2, alpha=0.85)
        ax2.scatter([s0["p50"] * 100], [y + 0.22], color="#9e2a2b", s=40, zorder=5, label="Dec 2026 (Today)" if i == 0 else "")
        ax2.plot([s1["p10"] * 100, s1["p90"] * 100], [y, y], color="#b5651d", lw=2.2, alpha=0.9)
        ax2.scatter([s1["p50"] * 100], [y], color="#b5651d", s=40, marker="s", zorder=5, label="+1 Yr (Dec 2027)" if i == 0 else "")
        ax2.plot([s2["p10"] * 100, s2["p90"] * 100], [y - 0.22, y - 0.22], color="#2d6a4f", lw=2.2, alpha=0.85)
        ax2.scatter([s2["p50"] * 100], [y - 0.22], color="#faf9f6", edgecolor="#2d6a4f", linewidth=1.6, s=42, marker="D", zorder=5, label="By 2030" if i == 0 else "")
    ax2.set_xlim(-3, 103)
    ax2.set_xticks([0, 20, 40, 60, 80, 100])
    ax2.set_xlabel("Probability (%) — Median & P10–P90 (80% CrI)")
    ax2.set_title("Tier 2: Operational Targeted Key Recovery (<=30d, <=$10M)\n(CA Signing Key / State VPN Class)", fontsize=10.5, pad=10)
    ax2.grid(axis="x", linestyle=":", linewidth=0.8)
    ax2.legend(loc="lower right", frameon=True, facecolor="#faf9f6", edgecolor="#e2ddd4", fontsize=8.5)

    fig.suptitle("Q-CARF Cryptographic Break Risk Assessment — ECC-256 (Dec 2026 to 2030, N = 50,000)", fontsize=12, y=0.97)
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    plt.savefig(FIG_DIR / "actor_probabilities_tier1_tier2.png", dpi=170)
    plt.close(fig)

    # Figure 2: World-State Posterior Comparison
    ach = data["ach_layer1_21_roots"]
    panel = data["panel_world_hypotheses"]
    pooled = data["world_hypothesis_pooled"]
    sources_plot = [
        ("Layer-1 ACH\n(Skeptic)", ach["skeptic"]),
        ("Layer-1 ACH\n(Reference)", ach["reference"]),
        ("Layer-1 ACH\n(Uniform)", ach["uniform"]),
        ("GPT-6.2 Astra\n(Blind Panel)", panel["gpt_6.2_astra"]),
        ("Qwen3.6 35B\n(Blind Panel)", panel["qwen3.6_local"]),
        ("Jev 1.14.0\n(Oracle)", panel["jev_1.14.0"]),
        ("Q-CARF Pooled\n(Model Input)", pooled),
    ]
    hyps = ["H0", "H1", "H2", "H3"]
    colors = {"H0": "#b8b2a6", "H1": "#1d4e89", "H2": "#9e2a2b", "H3": "#5f8d78"}
    text_colors = {"H0": "#191817", "H1": "#faf9f6", "H2": "#faf9f6", "H3": "#faf9f6"}
    h_labels = {
        "H0": "H0: Paranoia / Hype / Routine PQC",
        "H1": "H1: Real Pre-Op Classical ECC-256 Weakening",
        "H2": "H2: Operational Tier-2 Break Active Today",
        "H3": "H3: Quantum Horizon Pull-In",
    }
    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    x = np.arange(len(sources_plot))
    bottom = np.zeros(len(sources_plot))
    for h in hyps:
        vals = np.array([s[1][h] * 100.0 for s in sources_plot])
        ax.bar(x, vals, bottom=bottom, width=0.56, color=colors[h], label=h_labels[h], edgecolor="#faf9f6", linewidth=1.0)
        for xi, v in enumerate(vals):
            if v >= 6.5:
                ax.text(xi, bottom[xi] + v / 2, f"{v:.0f}%", ha="center", va="center", color=text_colors[h], fontsize=8.8, fontweight="bold")
        bottom += vals
    ax.set_xticks(x)
    ax.set_xticklabels([s[0] for s in sources_plot], fontsize=8.8)
    ax.set_ylabel("Posterior Probability (%)")
    ax.set_ylim(0, 105)
    ax.set_title("World-State Posterior: Bayesian ACH (21 Global Diagnostic Roots) vs. Multi-Model Panel", fontsize=11, pad=12)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=False, fontsize=8.8)
    ax.grid(axis="y", linestyle=":", linewidth=0.8)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "ach_posterior_comparison.png", dpi=170, bbox_inches="tight")
    plt.close(fig)

    # Figure 3: Sensitivity Tornado
    sens = data["sensitivity_spearman"]
    items = sorted(sens["nsa_tier2_2027"].items(), key=lambda kv: abs(kv[1]))
    d_names = [it[0] for it in items]
    nsa_v = [it[1] for it in items]
    anth_v = [sens["anthropic_tier2_2027"][k] for k in d_names]
    y = np.arange(len(d_names))
    fig, ax = plt.subplots(figsize=(10.0, 4.5))
    ax.barh(y + 0.17, nsa_v, height=0.31, color="#1d4e89", label="NSA / US IC (2027 Tier 2)")
    ax.barh(y - 0.17, anth_v, height=0.31, color="#b5651d", label="Anthropic (2027 Tier 2)")
    for yi, nv, av in zip(y, nsa_v, anth_v):
        n_lbl = "0.00" if abs(nv) < 0.005 else f"{nv:+.2f}"
        a_lbl = "0.00" if abs(av) < 0.005 else f"{av:+.2f}"
        ax.text(max(0.0, nv) + 0.015, yi + 0.17, n_lbl, va="center", fontsize=8.5, color="#191817")
        ax.text(max(0.0, av) + 0.015, yi - 0.17, a_lbl, va="center", fontsize=8.5, color="#191817")
    ax.set_yticks(y)
    ax.set_yticklabels(d_names, fontsize=9.2)
    ax.set_xlim(0, 0.78)
    ax.set_xlabel("Spearman Rank Correlation with 2027 Operational Break Probability")
    ax.set_title("Uncertainty Drivers (Sensitivity Tornado)\nPrimary Correlates of 2027 Tier-2 Operational Break Risk", fontsize=11, pad=10)
    ax.grid(axis="x", linestyle=":", linewidth=0.8)
    ax.legend(loc="lower right", frameon=True, facecolor="#faf9f6", edgecolor="#e2ddd4", fontsize=8.8)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "sensitivity_tornado.png", dpi=170)
    plt.close(fig)
    print("Rendered 3 editorial charts to", FIG_DIR)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
