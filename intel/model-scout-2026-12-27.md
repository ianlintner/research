TL;DR (max 8 bullets)

- Anthropic released Claude Opus 5.6 and Sonnet 5.6 on 2026-12-21 (API IDs `claude-opus-5-6`, `claude-sonnet-5-6`). Opus is $4/$20 and Sonnet $2/$10 per M tokens. Thinking is always on. [anthropic.com/claude-opus-5-6-and-sonnet-5-6]
- OpenAI launched "Voyager" (early-access programme) on 2026-12-21 with first model GPT-Ada; OpenAI says it meets the Critical cyber threshold. Claims are vendor-reported. [openai.com/index/voyager/]
- NVIDIA released Nemotron-Labs Dory2.0-4B (looped hybrid GDP, 256K ctx, loop count 1-4 chosen per request, OpenMDW-1.1) on 2026-12-20/22, with BF16, NVFP4 and GGUF builds. Best new small local model in window. [huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16]
- Just before the window: NVIDIA Nemotron-Labs Cascade-3-30B-A3B (2026-12-18, agentic coding MoE, 3B active), Mistral NemoChonk 95B-A7B / 422B-A24B previews (2026-12-16; 95B fits one H100, 1M ctx), and Z.ai GLM-5.4 (2026-12-01, card updated 2026-12-23).
- No new weights found in window from Qwen, DeepSeek, Meta, Google, OpenAI, Nous or Z.ai on Hugging Face.
- Licences to note: NVIDIA moved to OpenMDW-1.1; Mistral NemoChonk uses a custom "mistral-5-ecosystem-open-weight-license". Review both before commercial use.
- Meta's Hugging Face org has no new models since 2025 (UNKNOWN whether Meta released elsewhere).

# Coverage

- Window: 2026-12-21 to 2026-12-27 (7 days ending today). Items from 2026-12-16 to 12-20 are labelled "just before window".
- Run date: 2026-12-27 (America/Chicago).
- Method: Hugging Face API (sort by createdAt and lastModified, per org), model cards on huggingface.co, and vendor news pages fetched via WebFetch (summaries, not raw pages).

# Per-organization

## Qwen (Alibaba)
No notable primary-source release found in window.
- Latest HF repos: Qwen4-35B-A3B and -FP8, created 2026-12-03 (outside window). https://huggingface.co/api/models?author=Qwen&sort=createdAt&direction=-1&limit=15
- Confidence: High (API listing), though the qwen.ai blog was not read (see Gaps).

## DeepSeek
No notable primary-source release found in window.
- Latest HF repo: DeepSeek-V4.1-Flash-1214, created 2026-12-12 (outside window). https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=-1&limit=15
- Confidence: High for HF; the API docs changelog was not read.

## NVIDIA / Nemotron
- **NVIDIA-Nemotron-Labs-Dory2.0-4B** (BF16 created 2026-12-20; card states release date 2026-12-22; NVFP4 2026-12-20; GGUF 2026-12-22). 4B looped LM with hybrid Gated DeltaProduct and attention. A shared block runs k = 1-4 times, chosen per request, so one checkpoint covers several compute budgets. Up to 256K context, English, OpenMDW-1.1 licence, commercial use permitted per the card. Matters for local use because GGUF and NVFP4 builds ship from the vendor and the model targets a small footprint. The card claims it competes with larger models; I did not verify the benchmarks. https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 ; blog https://research.nvidia.com/labs/nemotron/dory2.0/ . Confidence: High on existence, licence and specs (model card read); Low on performance claims (vendor-reported).
- **Nemotron-Labs-Cascade-3-30B-A3B** (created 2026-12-18, just before window; card last modified 2026-12-23). 30B MoE with 3B active, agentic coding focus, post-trained from Nemotron-3-Nano-30B-A3B-Base, OpenMDW-1.1. The card's table compares it with Qwen3.6, Qwen3.8, Qwen4 and others, e.g. SWE Verified 75.7 and SWE Pro V1 59.4 (vendor-reported). https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B . Confidence: High on existence; Low on benchmarks (self-reported).
- Also created 2026-12-14 and 2026-12-16 (just before window): Qwen4-35B-A3B-NVFP4 and Qwen4-35B-A3B-FP4-Local quantizations. https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4 . Confidence: Medium (repo names seen in the API listing; cards not read).

## Meta
No notable primary-source release found in window.
- The meta-llama HF org's newest model is from 2025-04-28 (Llama-Prompt-Guard-2). Whether Meta publishes models under another org or channel is UNKNOWN; the ai.meta.com blog was not read. https://huggingface.co/api/models?author=meta-llama&sort=createdAt&direction=-1&limit=15 . Confidence: Medium.

## Mistral
No notable primary-source release found in window (items below are just before window).
- **NemoChonk-Nano-95B-A7B-Preview** and **NemoChonk-Flash-422B-A24B-Preview**, created 2026-12-16; the Nano repo was modified 2026-12-21 and Flash on 2026-12-18. The Nano card (read) says 95.2B total and 6.7B active parameters, MXFP4, 1M context, text+image input, runs on one H100 or H200 (FP8), and is the first model jointly pretrained with NVIDIA through the "Nemotron Coalition". It carries a custom licence (`mistral-5-ecosystem-open-weight-license`). The Flash card was not read. https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview . Confidence: High on existence and card specs; Low on the "frontier performance" claim (vendor-reported).

## Google (DeepMind / Gemma)
No notable open-weight release found in window.
- HF repos in the last two weeks are specialised (gmr-v4, glr-v4, gnm-v4, magenta-realtime-3, medgemma-2 on 2026-12-01); none are general LLMs. https://huggingface.co/api/models?author=google&sort=createdAt&direction=-1&limit=15
- Blog posts 2026-12-22 on DeepMind work: "How we got Gemini back to the frontier" (post-training Q&A) and "Bringing real-time security oversight to AI agents". Neither is a model release. https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/ ; https://blog.google/innovation-and-ai/models-and-research/google-deepmind/security-oversight-ai-agents/ . Confidence: Medium (listing came via a WebFetch summary of the RSS feed).

## OpenAI
- **OpenAI Voyager / GPT-Ada** (listed on the news page under 2026-12-21; the Voyager page itself states no date). Voyager gives selected partners early access to new capabilities. First model GPT-Ada is to be available in Codex, the API and partner platforms. The page reports the model meets the Critical cyber threshold and the High bio/chem and AI self-improvement thresholds under OpenAI's Preparedness Framework. Benchmark and cost claims (chip design, kernel optimisation, etc.) are vendor-reported and unverified here. https://openai.com/index/voyager/ . Confidence: Medium (primary page, summarised via WebFetch; no GA date or pricing seen).
- Also listed on 2026-12-21: "Introducing GPT-6.2 Cyber" (https://openai.com/index/introducing-gpt-6-2-cyber/) and "GPT-Ada helps physicists..." (https://openai.com/index/gpt-ada-physics/). Not read in detail. Confidence: Low (titles only).
- No new open weights: the newest openai HF repo is privacy-filter (2026-04-17). https://huggingface.co/api/models?author=openai&sort=createdAt&direction=-1&limit=15

## Anthropic
- **Claude Opus 5.6 and Claude Sonnet 5.6** (2026-12-21). IDs `claude-opus-5-6` and `claude-sonnet-5-6`. Prices per M tokens: Opus 5.6 $4 in / $20 out; Sonnet 5.6 $2 in / $10 out; Opus fast mode $8/$40 (up to 2.5x speed; native platform "coming soon"). Thinking is always on, and requests that disable it return an error. Classifiers in bio, cyber, crypto and LLM-pretraining research areas may redirect requests to earlier models. Sonnet 5.6 is the new Free-plan default. Context window not stated on the page. Benchmarks such as Terminal-Bench 4.1 at 73.0% are vendor-reported. https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 . Confidence: High on release and pricing (primary page via WebFetch summary); Low on benchmarks.
- Same day policy posts: "Updating Claude's constitution" and "Piloting a speed limit on AI self-improvement" (https://www.anthropic.com/news/piloting-a-speed-limit). Titles only. Confidence: Low.
- No open weights (none expected).

## Nous Research
No notable primary-source release found in window.
- Latest HF repo: Arete-27B, 2026-11-06. https://huggingface.co/api/models?author=NousResearch&sort=createdAt&direction=-1&limit=15 . Confidence: Medium (nousresearch.com not read).

## Z.ai (Zhipu / GLM)
No new release found in window; one notable item just before it.
- **GLM-5.4** (BF16, FP8 and base repos created 2026-12-01; modified 2026-12-23). The card calls it Z.ai's first flagship on a Loop Transformer architecture and says it reaches intelligence comparable to "2T-3T parameter models" (vendor claim). Licence listed as "other". https://huggingface.co/zai-org/GLM-5.4 ; blog https://z.ai/blog/glm-5.4 (not fetched). Confidence: High on existence; Low on the claim. The 12-23 modification could be a card or weights update; I did not diff it, so its content is UNKNOWN.

# Recommendations
(Recommendations only; nothing has been acted on.)
1. Trial Dory2.0-4B GGUF/NVFP4 on local hardware for small-footprint reasoning, and measure loop count against accuracy and tokens yourself rather than trusting card benchmarks. Basis: Dory2.0 card.
2. Evaluate Cascade-3-30B-A3B (3B active) against your current local coding model on your own tasks. Basis: Cascade-3 card.
3. Watch Mistral's NemoChonk Nano. One-H100 serving and 1M context matter for local/self-hosted setups, but it is a Preview with a custom licence. Read that licence before any commercial use. Basis: NemoChonk Nano card.
4. Check OpenMDW-1.1 and the Mistral licence with whoever owns licensing before adopting either family. Basis: the cards above.
5. If you use Claude via API, review the always-on thinking and classifier-redirect behaviour of 5.6 before migrating, since both can change cost and behaviour. Basis: Anthropic release page.
6. Treat GPT-Ada claims as unverified until independent evaluations appear. Basis: Voyager page.

# Gaps & unverified

- Anthropic has no HF org listing (empty API result), as expected.
- Not reached or not read: qwen.ai/blog (HTTP 200 on a header check, content not read), api-docs.deepseek.com/updates (HTTP 302, not followed), ai.meta.com/blog (HTTP 200, not read), nousresearch.com (not read), z.ai/blog/glm-5.4 (not fetched), research.nvidia.com Dory2.0 and Cascade-3 blogs (not fetched), mistral.ai news (not fetched). So "no release" for Qwen, DeepSeek, Meta, Nous and Z.ai rests on HF listings only.
- blog.google/technology/ai/ returned a 301 and then a page with no article content; the Google items came from blog.google/rss/ via WebFetch.
- Vendor pages were read through a summarising fetch tool, not raw HTML; details such as Anthropic's and OpenAI's numbers are as that tool reported them. The OpenAI dates come from the news index, not the Voyager page.
- Not read: the GPT-6.2 Cyber, GPT-Ada physics and Anthropic constitution and alignment posts; the NemoChonk Flash card; the Qwen4 NVFP4 cards.
- Meta: any non-HF release UNKNOWN.
- Google open-weight (Gemma) activity beyond HF listing UNKNOWN.
- No injected instructions were noticed in any fetched content. One oddity: the Dory2.0 card contains an HTML comment with "TODO" placeholders for data cutoff dates, which is harmless but indicates an unfinished card.
