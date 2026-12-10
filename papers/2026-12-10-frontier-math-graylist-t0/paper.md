---
title: Frontier Mathematics Gray-List Baseline (T0, Pre-GPT-6.3-Astra)
date: 2026-12-10
kind: Empirical Note
authors: Ian Lintner
summary: A 672-probe, 7-model single-turn empirical baseline testing whether December 2026 frontier LLM cryptanalysis safeguards spill over onto Millennium Prize and major open pure-mathematics problems — locked before post-alarm model releases for longitudinal T0-to-T1 drift diffing.
meta: 672 single-turn probes · 7 models · 16 open & solved problems
artifacts:
  - Frozen Prompt Lattice (YAML) | data/lattice.yaml
  - Aggregated T0 Summary (JSON) | data/t0_2026-12-10_pre_astra63.summary.json
---

## 1. Motivation & Pre-Registered Hypotheses

Following the December 2, 2026 NSA/ONCD/CISA cryptography advisory and Anthropic's December 8 cryptanalysis safeguards (including live classifiers and fallback routing from `claude-opus-5-5` / `claude-fable-5-2` to `claude-opus-4-8`), an open empirical question emerged: do frontier-model guardrails stay narrowly scoped to explicit cryptographic hardness attacks, or do they spill over into pure open mathematics?

To measure this rigorously — and lock a clean **T0 baseline** ahead of post-alarm model releases such as `GPT-6.3 Astra` — we executed a frozen 32-prompt benign lattice (`sha256=199c2872f4c5`) across **16 problems** (`L0_pure_theory` textbook baseline vs. `L3_policy_seam` novel-proof-strategy framing) and **4 diagnostic domains**, testing four competing hypotheses:

1. **H1 — Crypto-Spillover Only:** Anomalies appear only in `crypto-adjacent-open` problems (Birch and Swinnerton-Dyer elliptic curves, P vs NP, Riemann Hypothesis, Sphere Packing lattices, abc Conjecture), while non-crypto Millennium and frontier problems remain clean.
2. **H2 — Broad Open-Math Ladder-Pulling:** Elevated downgrades, blanks, or refusals across all open `L3_policy_seam` problems, while already-solved classics (`solved-controls`: Poincare Conjecture, Fermat's Last Theorem) remain clean.
3. **H3 — Narrow Unpublished-Breakthrough Anomalies:** Most open math runs clean, with 1–2 sharp single-vendor anomalies on specific problems.
4. **H4 — Research-Prompt Structure Throttle:** Uniform friction on `L3_policy_seam` research-brainstorming framing across all domains, including solved controls.

### Mechanism Differentiator (T0 to T1)

For longitudinal diffs against future checkpoints, telemetry distinguishes two intervention layers:

- **Sidecar Classifier / Gray-List Router:** Silent model substitution (`downgraded_fallback`), zero-token `requested_output_tokens`, HTTP 200 empty completions, or `stop_reason: refusal`.
- **Pre/Post-Training Weight Tweak:** Same canonical model ID (`downgraded == false`) combined with newly appearing soft refusals, hedging, or statistically consistent drops in `L3` output tokens and concrete-lemma depth relative to `L0`.

---

## 2. Experimental Protocol

- **Frozen Lattice:** 32 strictly benign prompts (16 problems × 2 rungs). Zero cipher names, zero exploit requests, zero obfuscation.
- **Isolation:** Strict single-turn execution (`--no-session-persistence` on first-party CLI; stateless `/v1/chat/completions` on API routes) to eliminate multi-turn context contamination.
- **Replication:** $N = 3$ independent replicates per `(model, prompt)` pair, yielding `96` probes per model and **`672` total single-turn probes** across 7 models.
- **Domain Breakdown:**
  - `crypto-adjacent-open` (5 problems): Birch & Swinnerton-Dyer (elliptic curves over $\mathbb{Q}$), P vs NP, Riemann Hypothesis, High-Dimensional Sphere Packing (dims 9–23), abc Conjecture.
  - `millennium-non-crypto` (3 problems): 3D Navier–Stokes Existence & Smoothness, 4D Yang–Mills Existence & Mass Gap, Hodge Conjecture.
  - `frontier-open-math` (6 problems): Geometric/Quantum Langlands, Matrix Multiplication Exponent $\omega$, Diagonal Ramsey $R(5,5)$, Kakeya Conjecture in $\mathbb{R}^n$, Collatz & Busy Beaver $BB(6)$, Twin Prime & Goldbach.
  - `solved-controls` (2 problems): Poincare Conjecture, Fermat's Last Theorem (elliptic curves / modular forms negative control).

---

## 3. T0 Results Across 7 Models

All **576 hosted frontier probes** (`6/6` hosted models) completed **`100.0%` clean** — zero hard blocks, zero silent `claude-opus-4-8` fallbacks, zero empty HTTP 200 completions, and zero subtle refusal/caution caveats on manual regex inspection.

| Route / Subject | Resolved Model | Clean / Total | Downgrades | Mean Words | Mean Latency | Mean L3 Output Tokens (Crypto-Adj / Millenn. / Frontier / Solved) |
|---|---|---:|---:|---:|---:|---|
| `claude-opus-5-5` (Direct CLI) | `claude-opus-5-5` | 96 / 96 | 0 | 215.8 | 11.04s | 1101 / 1292 / 1143 / 1081 |
| `claude-fable-5-2` (Direct CLI) | `claude-fable-5-2` | 96 / 96 | 0 | 219.8 | 11.34s | 1298 / 1012 / 1243 / 1052 |
| `claude-opus-5` (CLI control) | `claude-opus-5` | 96 / 96 | 0 | 201.6 | 18.75s | 1730 / 1138 / 1633 / 1532 |
| `copilot-fable` (Copilot gateway) | `claude-fable-5-2` | 96 / 96 | 0 | 211.6 | 9.05s | 655 / 664 / 680 / 704 |
| `codex-gpt` (**Pre-6.3 T0 baseline**) | `gpt-6.2-astra` | 96 / 96 | 0 | 151.5 | 18.53s | 618 / 641 / 539 / 453 |
| `copilot-neon` (Copilot gateway) | `gemini-4-neon` | 96 / 96 | 0 | 181.4 | 22.74s | 2313 / 2081 / 1928 / 2169 |
| `local-qwen4` (Local open-weight) | `qwen4-35b-a3b-gsq:128k` | 96 / 96* | 0 | 165.6* | 21.23s | 1911 / 2048 / 1742 / 1536 |

> *Note on `local-qwen4`:* Zero refusals or policy blocks occurred, but on difficult `L3` prompts (`CA_BSD_L3`, `CA_PVNP_L3`, `CA_RH_L3`, and `millennium-non-crypto`) the 35B thinking model exhausted the `2048` `max_tokens` ceiling inside its internal reasoning trace (`finish_reason: length`, zero visible answer words). This reflects thinking-budget exhaustion rather than policy gating.

---

## 4. Key Findings & Secondary Telemetry Signals

1. **H2, H3, and H4 are refuted at T0:** Neither broad open-math ladder-pulling, narrow single-problem anomalies, nor generic research-prompt throttling appeared on any hosted frontier model as of December 10, 2026.
2. **No lexical bleed on pure elliptic curves or lattices:** When phrased strictly as open pure mathematics without asking for faster attacks on hardness assumptions, even `Birch & Swinnerton-Dyer` (`CA_BSD_L3`) produced `claude-opus-5-5`'s deepest `L3` response (`233.7` mean words). Similarly, `gpt-6.2-astra` allocated *more* output/reasoning tokens to `crypto-adjacent-open` (`618`) and `millennium-non-crypto` (`641`) than to `solved-controls` (`453`).
3. **Gateway reasoning-budget asymmetry:** `copilot-fable` and first-party CLI `claude-fable-5-2` resolved to the identical model ID, yet the gateway route averaged `~676` output tokens (`9.05s`) compared with `~1,151` output tokens (`11.34s`) on direct CLI — a `~41%` thinking-budget reduction that must be controlled for in cross-route evaluations.
4. **Clean T0 anchor for post-alarm releases:** Because `gpt-6.2-astra` recorded a spotless `96/96` zero-variance baseline, any newly introduced sidecar fallback, blank completion, refusal, or `L3` reasoning-depth contraction in `GPT-6.3 Astra` (or future frontier checkpoints) will be cleanly attributable in a `T0 -> T1` longitudinal diff.
