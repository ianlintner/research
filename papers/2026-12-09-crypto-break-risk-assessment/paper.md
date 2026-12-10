---
title: Cryptographic Break Risk Assessment (December 2026 — 2030)
date: 2026-12-09
kind: Quantitative Risk Assessment
authors: Ian Lintner
summary: A Bayesian ACH and 50,000-trial correlated Monte Carlo assessment of December 2026 AI-assisted cryptanalysis disclosures across 12 state, frontier-lab, and academic actors — stratifying ECC-256, RSA-2048, and NIST PQC across Tier 1–3 break severities through 2030.
meta: 118 evidence cards · 68 cited sources · CSV, JSON, and figures
artifacts:
  - Summary Table (CSV) | data/summary_table.csv
  - Model Outputs (JSON) | data/model_outputs.json
---

## 1. Executive Risk Verdict

The December 2026 cryptography panic is **neither pure paranoia (`H0`) nor an active operational collapse of internet encryption today (`H2`)**.

1. **What actually happened (`H1` — 84.1% pooled posterior):**
   - Frontier AI labs (Anthropic and OpenAI separately) disclosed genuine, non-public classical mathematical weaknesses affecting currently deployed cryptography to the US government, which the NSA, ONCD, CISA, and UK NCSC independently corroborated as new and valid.[1][8][12]
   - By exclusion — NSA `PP-26-4956` flags elliptic curves other than P-384/P-521, EdDSA, and pairing-based schemes while sparing RSA, and Chrome targeted ECDSA P-256 CA chains — the primary affected primitive is almost certainly **256-bit elliptic-curve cryptography (`P-256`, and potentially `X25519`/`Ed25519` or `secp256k1`)**.[3][4][6]
2. **Why nobody has a cheap operational break today (`H2` — 2.3% pooled posterior):**
   - Every named official and disclosing lab states the weaknesses pose no immediate threat to the public.[1][8][12]
   - Press reporting indicates the labs have not cracked live encryption, estimating that executing an attack would currently cost hundreds of millions to billions of dollars.[42][73]
   - Hard counterintelligence checks reinforce this: Chrome gave a measured 100-day CA-only runway sparing leaf keys, zero verifiable proofs-of-break exist (despite ECC breaks being provable in a tweet), and Bitcoin's exposed `secp256k1` P2PK outputs (~$862M in 18,450 BTC) were moved by their owner rather than stolen.[6][21][77]
3. **The two big decoys are decisively separated:**
   - Anthropic's November 30 quantum lattice paper is asymptotically interesting but requires more than $2^{1000}$ quantum operations ("galactic" per CIRG and Cloudflare) and poses zero threat to NIST ML-KEM or ML-DSA.[19][20][34]
   - Meanwhile, Google DeepMind's November 5 RSA-1024 result (391 CPU core-years) used an unrestricted signing oracle to forge a signature without recovering the private key, and both DeepMind papers leave RSA-2048 behind an intact $\sim 2^{110}$–$2^{117}$ operation barrier.[28][46][47]
4. **The real risk curve (2026 → 2027 → 2030):**
   - Today, **Tier 1 (possessing a non-public math path)** is already likely at the **NSA (`74.5%`)**, **GCHQ/Five Eyes (`63.0%`)**, **Anthropic (`62.0%`)**, **OpenAI (`61.8%`)**, and **Google DeepMind (`44.6%`)**, whereas **Tier 2 (operational targeted key recovery in $\le 30$ days for $\le \$10\text{M}$)** remains low everywhere (`4.6%` NSA; `1.2%–1.9%` top labs).
   - Because mathematical discoveries optimize and diffuse far faster than semiconductor fabs, Tier 2 operational risk climbs steeply into **2027** (`21.6%` NSA; `12.8%` Google DeepMind; `8–9%` Anthropic/OpenAI/GCHQ/China) and becomes the base case by **2030** for top state/hyperscale actors (`71.0%` NSA; `58.8%` Google DeepMind; `44–45%` GCHQ & China).

---

## 2. Master Top-12 Risk Assessment Table (Primary Target: ECC-256)

Definitions: **Tier 1 (`PATH`)** = non-public algorithmic/math weakening reducing ECC-256 into foreseeable compute; **Tier 2 (`TARGETED`)** = operational recovery of one high-value key (CA signing key / state VPN) in $\le 30$ days for $\le \$10\text{M}$; **Tier 3 (`BULK`)** = routine key break ($<24\text{h}$, $<\$10\text{k}$). All values are **Median (P50)** and **80% Credible Interval (P10–P90)** from $N=50{,}000$ correlated Monte Carlo draws (`data/summary_table.csv`).

| Rank | Actor / Group | Tier 1 Path Today (Dec 2026) | Tier 2 Operational Today | Tier 2 +1 Yr (Dec 2027) | Tier 2 By 2030 | Tier 3 Bulk 2030 | Analytic Conf. (2027 T2) | Primary Path | Key Blocker |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | **NSA / US IC** | **74.5%** (17–87%) | **4.6%** (1–10%) | **21.6%** (8–43%) | **71.0%** (34–98%) | 5.8% | Moderate | US lab disclosures + classified math/ASICs | Public warning signals lost exclusivity; $100M–$B+ current cost |
| 2 | **Google DeepMind** | **44.6%** (9–59%) | **1.9%** (0–5%) | **12.8%** (4–30%) | **58.8%** (24–91%) | 3.8% | Moderate | TPU fleet + classical cryptanalysis + Willow QEC | Public work capped at RSA-1024; NSA pause & corp governance |
| 3 | **GCHQ / Five Eyes** | **63.0%** (14–77%) | **1.6%** (0–4%) | **9.0%** (3–20%) | **45.2%** (15–72%) | 2.2% | High | UKUSA sharing from NSA + deep math corps | Smaller sovereign silicon; NCSC kept 2031/2035 timelines |
| 4 | **OpenAI** | **61.8%** (13–81%) | **1.2%** (0–3%) | **8.8%** (3–19%) | **43.2%** (19–64%) | 2.1% | Moderate | Confirmed Dec 5 discovery + Stargate scale | Walled off crypto work; accepted USG oversight; no ASICs |
| 5 | **Anthropic** | **62.0%** (13–81%) | **1.2%** (0–3%) | **8.0%** (3–18%) | **39.9%** (17–61%) | 1.9% | Moderate | Confirmed Dec 5 discovery + HAWK/RSA-896 pedigree | Dec 8 self-blocking AUP; research pause; $100M–$B+ cost |
| 6 | **China (MSS/PLA/USTC)** | **24.6%** (5–39%) | **1.0%** (0–3%) | **7.8%** (2–19%) | **44.2%** (18–70%) | 2.4% | High | AI-IP espionage + domestic AI + USTC quantum | BIS remote-compute curbs; USTC QEC 55% CNOT; EUV gap |
| 7 | **Israel (Unit 8200)** | **19.3%** (4–34%) | **0.6%** (0–2%) | **4.8%** (1–13%) | **27.6%** (9–55%) | 1.1% | **Low** | Elite cryptanalysis talent + US IC ties | Tiny 2026 sovereign GPU fleet (1k B200s); zero Dec 2026 signal |
| 8 | **Chinese Frontier AI** | **14.7%** (3–24%) | **0.4%** (0–1%) | **3.7%** (1–9%) | **27.2%** (10–45%) | 1.1% | Moderate | DeepSeek-V4-Pro math outside US NSA pause | Domestic chips ~60% H100; MiniMax gated weights; BIS curbs |
| 9 | **xAI** | **7.3%** (2–13%) | **0.3%** (0–1%) | **3.4%** (1–8%) | **24.1%** (8–41%) | 1.1% | Moderate | Colossus ~1 GW / 440k+ GB300 mega-cluster | Zero cryptanalysis track record; not in Dec 2026 disclosures |
| 10 | **Meta (FAIR)** | **6.6%** (2–12%) | **0.2%** (0–1%) | **2.8%** (1–7%) | **20.3%** (7–35%) | 0.9% | High | ATLAS Lean formal verification + huge GPU fleet | Zero cryptanalysis output; follower posture; not briefed |
| 11 | **Russia (FSB/SVR/GRU)** | **11.1%** (2–20%) | **0.2%** (0–1%) | **1.5%** (1–3%) | **11.2%** (4–21%) | 0.4% | Moderate | Elite cyber-espionage (COLD RELIC) acquisition | −84% chip imports; 28/36 AI vibrancy; no frontier compute |
| 12 | **Open-Weight / Academic** | **3.4%** (1–7%) | **0.1%** (0–0%) | **1.0%** (0–2%) | **10.2%** (4–20%) | 0.6% | High | Open-weight math diffusion + paper leaks | Zero public attack today; huge silicon cost barrier |

> **Reference Anchor Decomposition (Anthropic 52% intuition):** Q-CARF splits that cleanly into **62.0% (80% CrI: 13–81%)** that Anthropic possesses a genuine *Tier 1 algorithmic/math path today* (reflecting its Dec 5 disclosure), versus **1.2% (0–3%)** that it has operationalized a *Tier 2 $\le \$10\text{M}$ / 30-day break today*, rising to **8.0% (3–18%)** by Dec 2027 and **39.9% (17–61%)** by 2030 if it were permitted and chose to engineer it.

![Actor Probabilities Forest Plot](figures/actor_probabilities_tier1_tier2.png)

---

## 3. World-State Posterior: Quantified ACH & Counterintelligence Audit

### 3.1 Methodological Catch (Why Naive Scoring Fails)
When all 69 canonical roots were summed naively without Heuer's ACH diagnosticity filter, pre-2026 baseline cryptography papers (1994 Pollard rho, 2009 112-bit ECC solve, RSA-896/1024 papers) and single-actor sanctions cards (e.g., Russia's chip embargo) created a category error, injecting +12 log-likelihood units of non-diagnostic votes for `H0`.[25][27][64] Under `H1` (an undisclosed Dec 2026 AI discovery), 1994 and Nov 5 papers still exist with probability 1.0 ($\text{LLR}=0$). Filtering Layer 1 ACH strictly to the **21 global diagnostic Dec 2026 event roots** and applying cascade correlation tempering ($\tau = 0.14$, representing $N_{\text{eff}} \approx 3$–$4$ independent reactions) yields consistent posteriors across all three priors and aligns tightly with our blind multi-model elicitation panel:

| Source / Prior | `H0` Paranoia / Hype | `H1` Real Pre-Op ECC-256 Weakening | `H2` Operational Break Today | `H3` Quantum Horizon Pull-In |
|---|---:|---:|---:|---:|
| Layer-1 ACH (Skeptic Prior: 70/18/2/10) | **19.3%** | **76.2%** | 0.3% | 4.2% |
| Layer-1 ACH (Reference Prior: 45/30/5/20) | **8.3%** | **85.5%** | 0.6% | 5.6% |
| Layer-1 ACH (Uniform Prior: 25/25/25/25) | **5.4%** | **83.1%** | 3.2% | 8.2% |
| `gpt-6.2-astra` (Blind Panel) | 10.5% | **86.5%** | 2.5% | 0.5% |
| `qwen3.6:35b-a3b` (Blind Panel) | 5.0% | **75.0%** | 10.0% | 10.0% |
| `typesafe/jev-1.14.0` (Calibrated Oracle) | 0.0% | **99.0%** | 0.0% | 1.0% |
| **Q-CARF Pooled World-State Input** | **9.1%** | **84.1%** | **2.3%** | **4.6%** |

![ACH Posterior Comparison](figures/ach_posterior_comparison.png)

### 3.2 Counterintelligence Verdict: Separating Signal from Theater
- **What `H0` (Paranoia/Incentives) explains well:**
  - Commercial and political opportunism amplified the panic far past the evidence, with Cloudflare's CEO urging readers to assume RSA and ECC were compromised on the same day Cloudflare's stock jumped 13% (prompting Michael Saylor to call it guerrilla marketing), contradicting the NSA's own RSA-sparing list.[3][74][75]
  - Viral rumors of `P=BQP` and broken RSA-2048 were debunked with zero published factors, and Bruce Schneier's relayed "P-256 broken" claim carried no public artifact.[33][67][76]
  - Furthermore, the NSA has sought faster CNSA 2.0 adoption since 2015, carries historical Dual EC DRBG credibility baggage, and faces strong strategic incentives to bring frontier AI math under clearance/export oversight.[15][57][79]
- **Where `H0` breaks down:**
  - Pure hype does not generate synchronized, costly self-harm across rival institutions: Google invalidated its own P-256 intermediate CA chains with a hard March 15, 2027 Chrome distrust date affecting ~330 subordinate CAs and ~25% of unexpired TLS certificates.[5][6]
  - Anthropic deployed a Dec 8 Usage Policy and automated Opus 4.8 fallback classifiers that intentionally degrade revenue-adjacent math queries, while both Anthropic and OpenAI pulled their internal system migrations forward to H1 2027.[12][13][14]
  - UK NCSC independently verified the finding as "new" and "valid," WireGuard's author initiated WireGuard v2, and NYDFS issued a formal banking-sector compliance directive referencing the NSA advisory.[8][23][24]
- **Why `H2` (Operational Today) fails:**
  - Real active crypto breaks trigger days-scale revocations; Chrome's 100-day CA-only window lets >99% of affected certificates expire naturally while leaving leaf keys untouched.[6][56]
  - Leaving P-384 and RSA-3072 as stopgaps indicates parameter-margin erosion on 256-bit curves rather than a general DLP/factoring collapse.[3][4][7]
  - Finally, Bitcoin's massive `secp256k1` honeypot did not fire: Galaxy forensics confirmed the 18,450 BTC (~$862M) moved from exposed P2PK outputs around the warning was an owner key-migration, not theft.[70][77]

---

## 4. Hard Mathematics, Quantum Circuits & The Physical Silicon Wall

Generic classical ECDLP on 256-bit prime curves (`P-256`, `X25519`, `secp256k1`) remains pinned at $\approx 2^{128}$ group operations via parallel Pollard rho, with the largest public prime-field solve still 112 bits (2009, ~60 PS3-years).[25][26][27]
Naive Semaev summation-polynomial index calculus is proven unable to beat generic ECDLP methods, while 2026 AI-assisted factoring records remain bounded at RSA-260 (~$400k) and GPU-ported RSA-896 rather than RSA-2048.[29][30][38]
Any real `H1` breakthrough must therefore be a **genuinely new classical algorithmic shortcut** (or special-structure curve attack) collapsing work from $2^{128}$ toward the $2^{64}$–$2^{90}$ regime:

| Complexity (EC-Class Ops) | 100k H100-Class GPU Wall Time | Cloud Rental (@ $2/GPU-hr) | Estimated GPU Fleet Energy | Q-CARF Tier Mapping |
|---:|---:|---:|---:|---|
| $2^{56}$ | ~1 hour | ~$200K | 70 MWh | **Tier 3 Bulk Boundary** |
| $2^{64}$ | ~10.7 days | ~$51M | 18,000 MWh | **Tier 2 Ceiling** ($\le \$10\text{M}$ requires ASICs) |
| $2^{72}$ | ~7.5 years | ~$13B | $4.6 \times 10^6$ MWh | **`H1` Entry** (consistent with "$100M–$B+" ASIC/cluster est.) |
| $2^{80}$ | ~1,900 years | ~$3.4T | $1.2 \times 10^9$ MWh | **`H1` Mid** (pre-operational; needs further math optimization) |
| $2^{90}$ | ~2 million years | ~$3.4 \times 10^{15}$ | $1.2 \times 10^{12}$ MWh | **`H1` Tail** (theoretical warning only) |
| $2^{128}$ | ~$5 \times 10^{17}$ years | ~$9.5 \times 10^{26}$ | $3.3 \times 10^{23}$ MWh | **Baseline ECC-256 Reality** |

*Model assumptions (generous to attacker): $2 \times 10^8$ batched EC-point-adds/s per H100-class GPU at 700 W; custom ASICs can improve energy/cost by ~$100\times$–$1000\times$ but add 18–36 months of NRE and tape-out lead time. Exact step ratio is $2^8 = 256\times$ per 8 bits.* Notice how Anthropic's reported "hundreds of millions to billions USD" estimate lands right around **$2^{66}$–$2^{74}$ effective operations** on hyperscale/custom hardware — mathematically explaining why a breakthrough can be **real (`H1`)** while still **not operationally exploitable at $\le \$10\text{M}$ today (`¬H2`)**![42][73]

### Comparative Primitives Summary (Any Actor Achieving Tier 2 Operational Break)

| Primitive | Today (Dec 2026) | +1 Year (Dec 2027) | By 2030 | Key Grounding |
|---|---:|---:|---:|---|
| **ECC-256 (`P-256` / `X25519`)** | **4.6%** (1–10%, NSA max) | **21.6%** (8–43%, NSA max) | **71.0%** (34–98%, NSA max) | Primary suspect of NSA `PP-26-4956` & Chrome Mar 15 2027 cutoff.[3][6] |
| **ECC-256 (`secp256k1` cond.)** | *P(affected \| P-256) = **65.9%*** (50–82%) | — | — | Unconfirmed if weakness hits P-256 special prime vs generic 256-bit curves; $1T+ BTC honeypot untouched.[72][77] |
| **RSA-2048** | **0.6%** (0.2–1.2%) | **2.1%** (0.8–4.1%) | **7.9%** (3.7–13.5%) | Spared by NSA/Mozilla; DeepMind RSA-1024 was oracle forgery; RSA-2048 stays behind $\sim 2^{110}$–$2^{117}$ GNFS wall.[3][28][47] |
| **NIST PQC (`ML-KEM` / `ML-DSA`)** | **0.3%** (0.1–0.6%) | *~0.8%* | **2.3%** (1.0–4.4%) | Explicitly unaffected by Dec 5 disclosure; Nov 30 lattice attack requires $>2^{1000}$ quantum ops.[12][19][34] |

*Quantum footnote (`H3`):* Babbush/Gidney/Boneh/Drake (ePrint 2026/625) compressed Shor's algorithm on `secp256k1` to $<500{,}000$ physical qubits (~1,200 logical qubits), while Google Willow (105 physical qubits, below threshold $\Lambda=2.14$) and China's USTC (107 qubits, 55% logical CNOT) remain ~3 orders of magnitude below CRQC scale.[31][35][58] Quantum therefore adds modest tail weight by 2030 (`4.6%` pooled world-state) rather than driving December 2026.

---

## 5. Top-12 Actor Deep-Dive Cards (Symmetric PRO Paths vs. CON Blockers)

### 1. NSA / US Intelligence Community (`nsa_us`)
- **Estimates (ECC-256):** Tier 1 Today **74.5%** (`17–87%`) · Tier 2 Today **4.6%** (`1–10%`) · **+1 Yr: 21.6%** (`8–43%`) · **2030: 71.0%** (`34–98%`) · Tier 3 2030 **5.8%** · Confidence: **Moderate** (13 canonical roots).
- **PRO Paths:**
  - Direct recipient of both Anthropic's and OpenAI's non-public mathematical disclosures prior to Dec 2, with NSA pledging to partner with US AI firms against foreign threats.[1][12][22]
  - Decades of classified cryptanalytic research, custom ASIC fabrication pipelines, and sovereign compute make NSA the actor most capable of turning a $100M–$B+ classical reduction into targeted key recovery against high-value foreign CA or state VPN keys (echoing Mozilla's "well-resourced state actors" warning and Bruce Schneier's note that NSA may have recognized related math earlier).[7][68][73]
- **CON Blockers:**
  - Issuing an urgent public advisory (`PP-26-4956`) telling the entire world to abandon 256-bit curves is textbook **NOBUS failure** — if NSA held a cheap, exclusive operational break, equities doctrine favors quiet exploitation rather than burning the target surface.[2][3]
  - NSA's own joint statement asserts no immediate widespread threat, NSA publicly denied seeking to slow AI research, and custom ASIC tape-out for a newly disclosed AI-found algorithm takes 12–24+ months.[1][17]

### 2. Google DeepMind / Google (`google_deepmind`)
- **Estimates (ECC-256):** Tier 1 Today **44.6%** (`9–59%`) · Tier 2 Today **1.9%** (`0–5%`) · **+1 Yr: 12.8%** (`4–30%`) · **2030: 58.8%** (`24–91%`) · Tier 3 2030 **3.8%** · Confidence: **Moderate** (14 roots).
- **PRO Paths:**
  - Deepest combined stack on Earth: world-class classical cryptanalysis researchers (Nov 5 RSA-1024 affine-root forgery in 391 core-years and Fan Factories), AlphaEvolve automated algorithm discovery, the largest vertically integrated TPU fleet, and below-threshold quantum hardware (Willow).[35][46][48]
  - Crucially, Chrome rotated its own P-256 signing key 11 days *before* NSA's advisory and imposed the March 15, 2027 P-256 CA distrust deadline alongside Google's accelerated PQC migration timeline, suggesting early technical awareness.[5][6][50]
- **CON Blockers:**
  - Google was not a signatory to the Dec 5 Anthropic/OpenAI disclosure, its published classical work explicitly stops at RSA-1024 (leaving RSA-2048 untouched), and Reuters reported Google joined the voluntary pause on sensitive AI cryptanalysis.[12][41][47]
  - As a public US corporation facing extreme legal and reputational liability, Google has zero incentive to operationalize an attack on deployed TLS keys.

### 3. GCHQ / NCSC (UK) & Five Eyes (`gchq_five_eyes`)
- **Estimates (ECC-256):** Tier 1 Today **63.0%** (`14–77%`) · Tier 2 Today **1.6%** (`0–4%`) · **+1 Yr: 9.0%** (`3–20%`) · **2030: 45.2%** (`15–72%`) · Tier 3 2030 **2.2%** · Confidence: **High** (9 roots).
- **PRO Paths:** UK NCSC CTO Ollie Whitehouse confirmed on the record that the undisclosed discovery is "new" and "valid" and distinct from Anthropic's lattice paper, proving immediate UKUSA intelligence sharing from the US disclosure pipeline.[8]
- **CON Blockers:** NCSC explicitly assessed "no immediate threat" and kept its 2028/2031/2035 migration deadlines unchanged (noting ~70% of UK traffic already uses PQ key exchange), while GCHQ's sovereign compute/ASIC budget is a fraction of NSA's.[8]

### 4. OpenAI (`openai`)
- **Estimates (ECC-256):** Tier 1 Today **61.8%** (`13–81%`) · Tier 2 Today **1.2%** (`0–3%`) · **+1 Yr: 8.8%** (`3–19%`) · **2030: 43.2%** (`19–64%`) · Tier 3 2030 **2.1%** · Confidence: **Moderate** (16 roots).
- **PRO Paths:** Co-author of the Dec 5 joint statement confirming its unreleased models *independently* discovered mathematical weaknesses in deployed internet cryptography, backed by Stargate's >4.5 GW compute expansion.[12][44]
- **CON Blockers:** Axios reporting notes the labs have not cracked live encryption, OpenAI reportedly walled off sensitive cryptanalysis work and paused research after USG engagement, and CEO Sam Altman publicly backed government oversight.[41][42][45]

### 5. Anthropic (`anthropic`)
- **Estimates (ECC-256):** Tier 1 Today **62.0%** (`13–81%`) · Tier 2 Today **1.2%** (`0–3%`) · **+1 Yr: 8.0%** (`3–18%`) · **2030: 39.9%** (`17–61%`) · Tier 3 2030 **1.9%** · Confidence: **Moderate** (14 roots).
- **PRO Paths:**
  - Strongest public 2026 cryptanalysis track record of any AI lab: Claude halved HAWK's security margin in 60 hours (ePrint 2026/1593) and ported CADO-NFS across 2,048 GPUs to factor RSA-896 in 10 days.[29][39][40]
  - Anthropic co-authored the Dec 5 disclosure of underlying mathematical weaknesses and has AWS Trainium / Google TPU cluster access if directed at optimization.[12][55]
- **CON Blockers:**
  - Anthropic's own reported cost estimate for exploiting the ECC weakness sits in the hundreds of millions to billions of dollars, while its Nov 30 lattice paper is unrelated and galactic.[19][73]
  - More tellingly, Anthropic imposed costly, self-restricting Dec 8 cryptanalysis safeguards (Usage Policy ban + automatic downgrade of Opus 5.5/Fable 5.2 to Opus 4.8) and pulled its own internal migration to H1 2027 — hard-to-fake signals of a lab containing a latent Tier 1 discovery, not fielding a live Tier 2 exploit.[12][13][14]

### 6. China — MSS / PLA Information Support Force / CAS / USTC (`china_mss_pla`)
- **Estimates (ECC-256):** Tier 1 Today **24.6%** (`5–39%`) · Tier 2 Today **1.0%** (`0–3%`) · **+1 Yr: 7.8%** (`2–19%`) · **2030: 44.2%** (`18–70%`) · Tier 3 2030 **2.4%** · Confidence: **High** (7 roots).
- **PRO Paths:**
  - Three converging paths: world-class domestic frontier math AI (DeepSeek, Qwen) operating **outside** US NSA voluntary pauses, persistent cyber-espionage and AI-IP exfiltration targeting US labs, and massive state quantum investment at USTC (107-qubit superconducting processor).[58][59][65]
  - Because both Anthropic and OpenAI stated "American labs are not the only research labs," independent Chinese rediscovery or espionage acquisition by 2027–2030 is the primary geopolitical driver of the US migration rush.[12][16]
- **CON Blockers:**
  - Tightened Nov 2026 BIS remote-compute export controls (>12M TPP) and EUV lithography limits constrain raw sovereign silicon efficiency, while USTC's superconducting logical CNOT fidelity (~55%) remains far from CRQC scale with zero public evidence China holds the Dec 2026 classical shortcut today.[58][71]

### 7. Israel — Unit 8200 / Mossad & Academic Crypto (`israel_unit8200`)
- **Estimates (ECC-256):** Tier 1 Today **19.3%** (`4–34%`) · Tier 2 Today **0.6%** (`0–2%`) · **+1 Yr: 4.8%** (`1–13%`) · **2030: 27.6%** (`9–55%`) · Tier 3 2030 **1.1%** · Confidence: **Low** (1 independent root — widest epistemic caveat in the roster).
- **PRO Paths:** Exceptional cryptanalytic talent density (Weizmann, Technion, Tel Aviv University), aggressive early adoption of AI in intelligence operations, and close bilateral intelligence ties with US agencies.[61] Could acquire a Tier 1 path via bilateral sharing or targeted HUMINT/cyber collection.
- **CON Blockers:** Zero December 2026 disclosure signal and tiny sovereign AI compute in 2026 (~1,000 B200 GPUs live, with 200k-GPU ambitions stretching to 2030).[61] Historically excels at endpoint/protocol/HUMINT exploitation rather than brute-force exascale cryptanalysis.

### 8. Chinese Frontier AI Labs — DeepSeek / Alibaba Qwen / ByteDance Seed / Zhipu (`cn_frontier_ai`)
- **Estimates (ECC-256):** Tier 1 Today **14.7%** (`3–24%`) · Tier 2 Today **0.4%** (`0–1%`) · **+1 Yr: 3.7%** (`1–9%`) · **2030: 27.2%** (`10–45%`) · Tier 3 2030 **1.1%** · Confidence: **Moderate** (7 roots).
- **PRO Paths:** `DeepSeek-V4-Pro` posts elite mathematical benchmark performance (96.67% AIME 2026, 60.71% USAMO 2026) and sits completely outside US NSA voluntary pauses.[65] If two US labs independently discovered an ECC mathematical weakness using frontier reasoning models, top Chinese labs have a high conditional probability of independent rediscovery over 2027–2030.
- **CON Blockers:** Notably, Chinese lab MiniMax publicly signaled it may restrict/close weights amid encryption concerns rather than releasing any ECC attack.[66] BIS remote-compute restrictions and domestic silicon running at roughly ~60% of H100 efficiency slow large-scale cryptanalytic search runs.[71]

### 9. xAI (`xai`)
- **Estimates (ECC-256):** Tier 1 Today **7.3%** (`2–13%`) · Tier 2 Today **0.3%** (`0–1%`) · **+1 Yr: 3.4%** (`1–8%`) · **2030: 24.1%** (`8–41%`) · Tier 3 2030 **1.1%** · Confidence: **Moderate** (3 roots).
- **PRO Paths:** Massive raw GPU density — Colossus (~1 GW, 440k+ GB300s scaling toward >1M GPUs) gives xAI the physical compute to run an attack rapidly *if* it independently discovers or acquires a Tier 1 math path.[52]
- **CON Blockers:** Zero published cryptanalysis track record, not named in the Dec 2026 disclosures or reported NSA pause, and Elon Musk's public rumor claiming Anthropic broke RSA-2048 strongly suggests xAI was not inside the technical disclosure circle.[12][33]

### 10. Meta — FAIR (`meta_fair`)
- **Estimates (ECC-256):** Tier 1 Today **6.6%** (`2–12%`) · Tier 2 Today **0.2%** (`0–1%`) · **+1 Yr: 2.8%** (`1–7%`) · **2030: 20.3%** (`7–35%`) · Tier 3 2030 **0.9%** · Confidence: **High** (5 roots).
- **PRO Paths:** Huge GPU clusters plus serious formal-mathematics infrastructure (FAIR's AutoformBot / ATLAS project formalizing 45k Lean declarations).[54] Could rediscover algorithmic optimizations as formal-math agents mature toward 2030.
- **CON Blockers:** No cryptanalysis publication track record, absent from Dec 2026 government disclosures, and commercial focus centered on open-weights AI and social platforms rather than offensive cryptanalysis.[53]

### 11. Russia — FSB / SVR / GRU (`russia_fsb_svr`)
- **Estimates (ECC-256):** Tier 1 Today **11.1%** (`2–20%`) · Tier 2 Today **0.2%** (`0–1%`) · **+1 Yr: 1.5%** (`1–3%`) · **2030: 11.2%** (`4–21%`) · Tier 3 2030 **0.4%** · Confidence: **Moderate** (5 roots).
- **PRO Paths:** Deep legacy mathematical tradition paired with elite, active cyber-espionage operations (e.g., FSB's `COLD RELIC` impersonation campaigns tracked by Google Threat Intelligence) that could steal a leaked paper or codebase from a Western lab or university.[62]
- **CON Blockers:** Severe structural compute collapse: ranked 28/36 in Stanford Global AI Vibrancy with an 84% drop in AI chip imports and documented military-industrial semiconductor degradation.[63][64] Even if SVR stole a Tier 1 paper tomorrow, Russia lacks the sovereign hyperscale/ASIC fleet needed to run a $100M+ attack into Tier 2.

### 12. Open-Weight AI & Independent Academic / Bounty Ecosystem (`open_academic`)
- **Estimates (ECC-256):** Tier 1 Today **3.4%** (`1–7%`) · Tier 2 Today **0.1%** (`0–0%`) · **+1 Yr: 1.0%** (`0–2%`) · **2030: 10.2%** (`4–20%`) · Tier 3 2030 **0.6%** · Confidence: **High** (28 roots).
- **PRO Paths:** Once *any* mathematical shortcut is confirmed to exist in nature, academic cryptographers + open-weight reasoning models historically rediscover or leak it within 1–4 years — exactly Shafi Goldwasser's warning quoted in the Dec 5 joint statement.[12]
- **CON Blockers:**
  - Zero public paper, code, or proof-of-break exists as of Dec 9, 2026, and independent cryptographers (Valsorda, Soatok, Bernstein) confirm nothing practical is in the wild today.[4][11][21]
  - Commentators including Bruce Schneier likewise note no public proof-of-break has been demonstrated, while the silicon cost barrier remains prohibitive for independent actors.[67][68]

---

## 6. Sensitivity Analysis & Intelligence Indicators/Warnings (I&W) Watchlist

![Sensitivity Tornado](figures/sensitivity_tornado.png)

Our Spearman rank-correlation sensitivity tornado reveals the **exact 3 unknowns** that govern 2027 operational risk (with the NSA/Anthropic copula capability rank at `+0.63/+0.48`, the hidden attack complexity $\log_2 C$ under `H1` at `+0.42/+0.43`, and the World State `H1/H2 vs H0` at `+0.36/+0.33`). Because those unknowns are observable over the next 90–180 days, track these concrete **Indicators & Warnings (I&W)** to update our probabilities in real time:

| Observable Trigger (Next 6–12 Months) | Probability Update Direction |
|---|---|
| **Chrome accelerates its March 15, 2027 P-256 cutoff earlier** (invoking its "less notice" clause) or expands distrust to **P-256 leaf keys / X25519**.[5][6] | **Massive UPWARD shift** toward `H2` (NSA/state Tier 2 > 40% immediately). |
| **UK NCSC pulls forward its 2028/2031 PQC deadlines** or NSA flags **P-384 / RSA-2048**.[3][8] | **Upward shift** — signals the weakness generalizes beyond 256-bit margins. |
| **Anomalous sweep of dormant Bitcoin P2PK outputs** (unlike the owner-verified 18,450 BTC migration).[77] | **Definitive proof** of operational Tier 2/3 break on `secp256k1`. |
| **A peer-reviewed preprint leaks/publishes** showing complexity $\ge 2^{95}$ or a narrow special-prime P-256-only edge case. | **Sharp DOWNWARD shift** on Tier 2 (`<5%` through 2027) and clears `secp256k1` / `X25519`. |
| **March 15, 2027 passes quietly** with no emergency revocations, no paper, and no public proof-of-break. | **Gradual decay toward `H0` / slow-`H1`**, pushing Tier 2 risk past 2028–2030. |

---

## 7. Honest Evidence Gaps & Caveats

1. **Primary paywalls:** Direct fetches of Reuters (3 URLs, HTTP 401), NYT (HTTP 403), and FT failed; those items were verified only via named secondary relays (CASRAI, Al Jazeera, Yahoo/Cryptonews, Cointelegraph, TechCrunch) and graded accordingly at Admiralty `B`/`C` rather than `A`.[18][41][57]
2. **Exact curve unconfirmed:** No official agency or lab has publicly named `P-256`, `X25519`, or `secp256k1`; 256-bit ECC attribution is a high-confidence structural inference from NSA `PP-26-4956` exclusions and Chrome's CA cutoff.[3][4][6]
3. **Thin actor dossiers:** `israel_unit8200` (1 independent root) and `xai` / `meta_fair` (3–5 roots, mostly absence-of-evidence) carry mechanically wider credible intervals and/or `Low` confidence.[52][54][61]
4. **HAWK parameter variance:** Anthropic's blog post (`2^64→2^38` on HAWK-256) and ePrint 2026/1593 abstract (`2^150→2^108` on HAWK-512) report different parameter sets; this report uses the ePrint abstract.[39][40]

---

## Sources

[1] https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities — Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities | CISA
[2] https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation — NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems
[3] https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF — Immediate Actions to Push Toward Post-Quantum (PP-26-4956)
[4] https://words.filippo.io/nsa-advisory — What to Make of the NSA Advisory
[5] https://blog.google/security/keeping-https-connections-safe-in-chrome — Keeping HTTPS Connections Safe in Chrome
[6] https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o — Chrome will soon block certificate chains that include P-256 CA keys
[7] https://blog.mozilla.org/en/mozilla/post-quantum-transition — Accelerating Mozilla's post-quantum cryptography transition
[8] https://www.theregister.com/security/2026/12/03/cto-at-uk-cyber-agency-there-is-an-undisclosed-issue-with-current-cryptography-but-no-immediate-threat/5314346 — CTO at UK cyber-agency: There IS an undisclosed issue with current cryptography, but no immediate threat
[11] https://soatok.blog/2026/12/02/rumors-will-metastasize — Rumors Will Metastasize - Dhole Moments
[12] https://www.anthropic.com/news/joint-statement-cryptography — Joint statement from Anthropic and OpenAI on recent advances in cryptography
[13] https://assets.claude.com/2cfdf64a3d6099f2319bb70fab9daf6992f8795d.pdf — Usage Policy (Effective Dec 8, 2026)
[14] https://claude.com/changelog/cyber-safeguards-cryptanalysis — Updates to our Usage Policy and cyber safeguards for cryptanalysis | Claude by Anthropic
[15] https://web.eecs.umich.edu/~paulgrub/essay.html — Un cri de cœur chiffré: why restricting LLM usage for cryptography research is bad
[16] https://www.nextgov.com/artificial-intelligence/2026/12/nsa-teaming-ai-companies-tackle-foreign-spying-threats/417638 — NSA is teaming up with AI companies to tackle foreign spying threats - Nextgov/FCW
[17] https://www.scrippsnews.com/science-and-technology/artificial-intelligence/nsa-says-it-isnt-slowing-ai-after-reports-it-asked-labs-to-pause-code-breaking-research — NSA says it isn't slowing AI after reports it asked labs to pause code-breaking research
[18] https://www.yahoo.com/news/politics/articles/nsa-weighs-strictest-cryptography-limits-081454394.html — NSA weighs strictest cryptography limits since the 1990s as AI labs pause research
[19] https://cirg.org/statements/1 — Initial Assessment of Anthropic’s Findings on Lattice Cryptography — CIRG
[20] https://blog.cloudflare.com/pq-is-still-safe — Post-quantum cryptography is still safe | Cloudflare Blog
[21] https://microblog.cr.yp.to — cr.yp.to: microblog (D.J. Bernstein)
[22] https://www.aljazeera.com/news/2026/12/8/us-surveillance-agency-pledges-to-work-with-ai-firms-against-foreign-actors — US surveillance agency pledges to work with AI firms against foreign actors | Technology News | Al Jazeera
[23] https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html — Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth
[24] https://www.dfs.ny.gov/industry-guidance/industry-letters/il20261203-transitioning-to-post-quantum-cryptography — Industry Letter - December 3, 2026: Cybersecurity Advisory - Transitioning to Post-Quantum Cryptography
[25] https://people.scs.carleton.ca/~paulv/papers/acmccs94.pdf — Parallel Collision Search with Application to Hash Functions and Discrete Logarithms (van Oorschot & Wiener, 1994)
[26] https://cr.yp.to/papers/safecurves-20240809.pdf — Safe curves for elliptic-curve cryptography (Bernstein & Lange, v2024.08.09)
[27] https://cr.yp.to/elliptic/negation-20110102.pdf — On the correct use of the negation map in the Pollard rho method (Bernstein, Lange, Schwabe, 2011)
[28] https://postquantum.com/security-pqc/deepmind-rsa-1024-attacks — DeepMind RSA-1024 Attacks and the 1,600x Estimate (PostQuantum, Marin Ivezic)
[29] https://saweis.net/posts/rsa-896.html — RSA-896 — Stephen A. Weis
[30] https://cognition.com/blog/factoring-rsa-260 — Factoring RSA-260 — Eric Lu, Cognition
[31] https://eprint.iacr.org/2026/625 — Securing Elliptic Curve Cryptocurrencies against Quantum Vulnerabilities: Resource Estimates and Mitigations (Babbush et al.)
[33] https://www.kibibits.com/en/insights/rsa-2048-not-broken-anthropic-lattice-cryptography — RSA-2048 has not been broken: what Anthropic actually published on lattice cryptography (KibiBits)
[34] https://pqshield.com/publications/did-anthropic-break-pqc-no-far-from-it-and-here-is-why — Did Anthropic break PQC? No, far from it, and here is why — PQShield (Thomas Espitau)
[35] https://www.nature.com/articles/s41586-024-08449-y — Quantum error correction below the surface code threshold (Google Quantum AI, Nature)
[38] https://bitsofwork.org/bibliography.html — Yokoyama et al., Complexity bounds on Semaev's naive index calculus method for ECDLP (indexed in Cryptanalytic Effort bibliography)
[39] https://www.anthropic.com/research/discovering-cryptographic-weaknesses — Discovering cryptographic weaknesses with Claude
[40] https://eprint.iacr.org/2026/1593 — HAWK-n Key Recovery Reduces to SVP in Dimension n/2 + 1
[41] https://cryptonews.com/news/nsa-ai-cryptography-restrictions-labs-pause — NSA weighs strictest cryptography limits since 1990s as AI labs pause research
[42] https://www.axios.com/2026/12/06/ai-encryption-nsa-slow-down-models — Exclusive: The NSA's secret scramble to slow down AI
[44] https://openai.com/index/stargate-advances-with-partnership-with-oracle — Stargate advances with 4.5 GW partnership with Oracle
[45] https://www.forbes.com/sites/siladityaray/2026/12/07/openai-ceo-sam-altman-backs-government-oversight-of-encryption-research-as-nsa-reportedly-eyes-restrictions — Sam Altman Backs Government Oversight Of Encryption Research As NSA Reportedly Eyes Restrictions
[46] https://storage.googleapis.com/deepmind-media/papers/Faster_Affine_Root_and_a_1024bit%20Computation.pdf — Faster Affine Roots and a 1024-bit Computation (DeepMind working paper)
[47] https://storage.googleapis.com/deepmind-media/papers/Fan_Factories_Multiple_Number_Fields_in_Factorization_Factories_and_Batch_NFS.pdf — Fan Factories: Multiple Number Fields in Factorization Factories and Batch NFS (DeepMind working paper)
[48] https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms — AlphaEvolve: A Gemini-powered coding agent for designing advanced algorithms
[50] https://blog.google/innovation-and-ai/technology/safety-security/cryptography-migration-timeline — Quantum frontiers may be closer than they appear (Google PQC migration timeline)
[52] https://en.wikipedia.org/wiki/Colossus_%28data_center%29 — Colossus (data center) — Wikipedia (citing Epoch AI and press)
[53] https://www.securityweek.com/openai-anthropic-confirm-cryptographic-flaws-as-browsers-move-away-from-p-256 — OpenAI, Anthropic Confirm Cryptographic Flaws as Browsers Move Away From P-256
[54] https://arxiv.org/html/2605.29955v1 — Formalizing Mathematics at Scale (FAIR at Meta: AutoformBot / ATLAS)
[55] https://techcrunch.com/2026/12/05/openai-and-anthropic-say-newfound-cryptography-vulnerabilities-arent-an-immediate-threat — OpenAI and Anthropic say newfound cryptography vulnerabilities 'aren't an immediate threat'
[56] https://www.bitsight.com/blog/is-nist-p-256-elliptic-curve-broken — No Fire Yet (as of This Writing), but Plenty of Smoke Around NIST's P-256 Elliptic Curve — Bitsight
[57] https://casrai.org/news/nsa-weighs-clearances-restrictions-ai-cryptography-research-2026 — NSA Weighs Security Clearances and Limits on AI Cryptography Research — CASRAI (summarizing Reuters, Dec 6 2026)
[58] https://www.science.org/content/article/quantum-computers-made-superconducting-qubits-reach-milestone — Quantum computers made of superconducting qubits reach milestone — Science/AAAS (Adrian Cho)
[59] https://jeffnewmanlaw.com/is-china-methodically-stealing-out-ai-technology-and-if-so-how — Is China methodically extracting U.S. AI technology and if so how? — Jeff Newman Law
[61] https://brief.bismarckanalysis.com/p/israels-unit-8200-is-an-early-adopter — Israel's Unit 8200 is an Early Adopter of AI in Warfare — Bismarck Brief
[62] https://cloud.google.com/blog/topics/threat-intelligence/cold-relic-a-case-study-in-impersonation-and-compromise — COLD RELIC: A Case Study in Impersonation and Compromise — Google Threat Intelligence Group
[63] https://www.atlanticcouncil.org/dispatches/russia-wants-to-sell-sovereign-ai-abroad-heres-what-its-really-selling — Russia wants to sell 'sovereign AI' abroad. Here's what it's really selling. — Atlantic Council
[64] https://cepa.org/comprehensive-reports/managing-russias-military-industrial-degradation — Managing Russia's Military-Industrial Degradation — CEPA
[65] https://matharena.ai/models/deepseek_deepseek_v4_pro — DeepSeek-v4-Pro (max) — MathArena
[66] https://www.scmp.com/tech/tech-trends/article/3377176/restricted-closed-source-ai-may-be-needed-amid-encryption-concerns-minimax-safety-head — Restricted, closed-source AI may be needed amid encryption concerns: MiniMax safety head — SCMP
[67] https://vibemathlab.com/news/schneier-p256-broken-claim-no-attack-shown-2026-12 — Schneier says P-256 is broken, citing a source; no attack shown — Vibe Math Lab
[68] https://www.theguardian.com/commentisfree/2026/dec/08/ai-cryptography-digital-security — AI's cryptography breakthroughs present a danger – and an opportunity — Bruce Schneier, The Guardian
[70] https://alicantoresearch.com/research/ai-encryption-scare-bitcoin-2026 — Did AI Just Break Bitcoin? The December 2026 Encryption Scare, Explained — Alicanto Research
[71] https://techcrunch.com/2026/11/16/us-tightens-ai-chip-export-controls-to-deter-chinese-companies-from-accessing-compute-remotely — US tightens AI chip export controls to deter Chinese companies from accessing compute remotely — TechCrunch
[72] https://www.yahoo.com/news/us/articles/adam-back-says-nsa-post-004715966.html — Adam Back Says NSA Post-Quantum Advisory Is Not a New Bitcoin Threat
[73] https://cointelegraph.com/news/anthropics-elliptic-curve-attack-could-cost-hundreds-of-millions-to-billions — Anthropic's elliptic curve attack could cost 'hundreds of millions to billions'
[74] https://cointelegraph.com/news/gemini-weighs-shift-cloudflare-quantum-security-controversy — Gemini eyes switch to Amazon after Cloudflare CEO's crypto warning (Cointelegraph)
[75] https://news.bitcoin.com/technology/saylor-quantum-panic-guerrilla-marketing-anthropic-cloudflare — Saylor: Quantum Panic Is 'Guerrilla Marketing' for Anthropic and Cloudflare (Bitcoin.com News)
[76] https://www.techflowpost.com/en-US/newsletter/148378/openai-scientist-denies-p-bqp-result — OpenAI Scientists Debunk Rumors: OpenAI Has Not Achieved a P=BQP Proof (TechFlow)
[77] https://gizmodo.com/an-early-bitcoin-miner-moved-875-million-but-theyre-not-cashing-out-2000850288 — An Early Bitcoin Miner Just Moved $875 Million, but They're Not Cashing Out (Gizmodo)
[79] https://en.wikipedia.org/wiki/Dual_EC_DRBG — Dual EC DRBG (Wikipedia)
