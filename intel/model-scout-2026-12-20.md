TL;DR (max 8 bullets)
- Mistral released "Mistral 5" Nano (95.2B-A6.7B, 1x H100/H200) and Flash (422B-A24B, 1M ctx) as open-weight *Previews* on 2026-12-16, jointly pretrained with NVIDIA; new "Mistral 5 Ecosystem Open-Weight License" (MIT-modified, commercial licence needed for MaaS operators or >$1B revenue). Biggest local/open item of the week.
- NVIDIA released Nemotron-Labs Cascade-3-30B-A3B (2026-12-18, OpenMDW-1.1): 30B MoE / 3B active, agentic-coding focus; vendor-reported Terminal Bench 2.1 85.3, SWE Verified 75.7 (self-reported).
- NVIDIA published an NVFP4 quantization of Qwen4-35B-A3B (2026-12-14, Apache-2.0) - a vendor quant for Blackwell-class local/server use.
- DeepSeek V4.1-Flash-1214 (HF created 2026-12-12, API changelog dated 2026-12-14, MIT) sits on the window edge; agent/long-horizon gains, API price unchanged.
- OpenAI announced GPT-Live-1.2 (full-duplex video) on 2026-12-18 - a product/closed release, not a flagship text-model change; details not read (UNKNOWN).
- Anthropic: no new model in window; latest model release on newsroom is Claude Fable 5.2 / Mythos 5.2 (2026-11-09). In-window items are science/policy only.
- No notable primary-source release found in window for Qwen, Meta, Google (LLM), Nous Research, Z.ai.

## Coverage
- Window: 2026-12-13 to 2026-12-20 (inclusive). Run date: 2026-12-20 (America/Chicago).
- Method: Hugging Face API listings per org (sorted by createdAt), model cards/READMEs, vendor newsrooms/changelogs. Fetched content treated as untrusted data.

## Per-organization

### Qwen (Alibaba)
No notable primary-source release found in window. Latest HF items: Qwen4-35B-A3B and -FP8 created 2026-12-03 (outside window). https://huggingface.co/api/models?author=Qwen&sort=createdAt&direction=-1&limit=12 
Confidence: Medium - HF listing only; no Qwen blog/GitHub checked (GitHub API returned 403).
Related: third-party-hosted NVFP4 quant of Qwen4 by NVIDIA, see NVIDIA.

### DeepSeek
- DeepSeek-V4.1-Flash-1214: HF repo created 2026-12-12 (one day before window), API changelog dated 2026-12-14; MIT licence; text+image input. Changelog claims agent-capability gains for long-horizon tasks (Terminal Bench 4.1: 61.1, OSWorld V2.1 83.3 on an offline subset; vendor-reported, Claude Code harness for coding scores), same API pricing, model name `deepseek-flash`; says it was jointly trained on NVIDIA and Ascend 950DT GPUs. Why it matters: open MIT weights, incremental update to a Flash-tier model; hardware size not checked.
  URLs: https://api-docs.deepseek.com/updates , https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
  Confidence: High on existence/licence/dates (primary); Medium on benchmark meaning (self-reported).

### NVIDIA / Nemotron
- Nemotron-Labs Cascade-3-30B-A3B (HF created 2026-12-18): open 30B MoE, 3B active, post-trained from Nemotron-3-Nano-30B-A3B-Base via Cascade RL + multi-domain on-policy distillation; licence OpenMDW-1.1 (not gated). Model card (vendor-reported) lists SWE Verified 75.7, SWE Multilingual 73.1, Terminal Bench 2.1 85.3 vs. Qwen4-35B-A3B 85.7. Matters: small-active-param agentic coding model viable on a single consumer/prosumer GPU after quantization (VRAM not verified).
  URL: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B (blog link in card: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/ - not fetched)
  Confidence: High (existence/licence); Medium (benchmarks self-reported).
- Qwen4-35B-A3B-NVFP4 (HF created 2026-12-14): NVIDIA ModelOpt FP4 quant of Qwen's model, Apache-2.0, context up to 1,048,576 listed. Matters: vendor quantization for Blackwell-class FP4 inference.
  URL: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
  Confidence: High.
- Co-developed with Mistral (see below) via the "Nemotron Coalition".

### Meta
No notable primary-source release found in window. Meta's blog newest listed items are from July 2026 (Muse Spark 1.1, 2026-07-09); meta-llama HF org last new repos are 2025-04. https://ai.meta.com/blog/ , https://huggingface.co/api/models?author=meta-llama&sort=createdAt&direction=-1&limit=12
Confidence: Medium - the facebook HF org and Meta GitHub were not checked.

### Mistral
- Mistral 5 Nano Preview ("NemoChonk-Nano-95B-A7B-Preview", HF created 2026-12-16): 95.2B total / 6.7B active MoE, MXFP4, 1M context, text+image in, runs on 1x H100/H200 per card; adjustable reasoning effort. Card says first model jointly pretrained with NVIDIA.
  URL: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Mistral 5 Flash Preview ("NemoChonk-Flash-422B-A24B-Preview", 2026-12-16): 422.1B / 24.1B active, 1M context, needs 8xH100 / 4xH200 / 2xB200 per card; multimodal input.
  URL: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licence: new "Mistral 5 Ecosystem Open-Weight License" (modified MIT): separate commercial licence required if licensee operates a Model-as-a-Service business or has >US$1B 12-month revenue. Not OSI-open; check before commercial hosting. https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/raw/main/LICENSE.md
- Blog "Mistral 5. Nano and Flash" listed 2026-12-17 on https://mistral.ai/news (post body not read).
  Confidence: High (existence, specs, licence from model cards); Low-Medium on "frontier-matching" claim (marketing, no benchmarks verified).

### Google (incl. DeepMind / Gemma)
No notable primary-source release found in window for LLM/Gemma. HF in-window items are non-LLM: google/gnm-v4 (3D head model, Apache-2.0, 2026-12-15), gmr-v4/glr-v4 (2026-12-16, not inspected). Latest Gemma-family: medgemma-2 (2026-12-01, outside window). https://huggingface.co/google/gnm-v4 , https://huggingface.co/api/models?author=google&sort=createdAt&direction=-1&limit=12
Confidence: Medium - Gemini/DeepMind blog posts not parsed (page body was navigation only); Gemini API changelog not checked.

### OpenAI
- GPT-Live-1.2 with full-duplex video announced 2026-12-18 (listed as "Release" on newsroom). Closed/product release; capability details UNKNOWN (post not opened). No new open-weight releases (latest HF: privacy-filter 2026-04-17).
  URL: https://openai.com/news/ , https://huggingface.co/api/models?author=openai&sort=createdAt&direction=-1&limit=12
  Confidence: Low-Medium - title/date from newsroom listing only. Newsroom nav lists GPT-6.3 Astra as latest advancement, date UNKNOWN.

### Anthropic
No notable primary-source release found in window. Newsroom in-window: "Introducing Claude Conjectures" (2026-12-17, science catalog + grants, not a model), risk-assessment update (2026-12-10, outside window). Most recent models: Claude Fable 5.2 and Mythos 5.2 (2026-11-09, outside window). Anthropic publishes no HF org models (API returned empty).
URL: https://www.anthropic.com/news
Confidence: High for "no model release", based on the newsroom listing.

### Nous Research
No notable primary-source release found in window. Latest HF: Arete-27B (2026-11-06, outside window, Qwen3.8-27B post-train). Blog mentions Hermes Mobile, Microsoft partnership, $90M raise - undated in the fetched text, not assessed.
URLs: https://nousresearch.com/blog , https://huggingface.co/api/models?author=NousResearch&sort=createdAt&direction=-1&limit=12
Confidence: Medium.

### Z.ai (Zhipu / GLM)
No notable primary-source release found in window. Latest HF: GLM-5.3 and GLM-5.3-Flash (2026-08-25). https://huggingface.co/api/models?author=zai-org&sort=createdAt&direction=-1&limit=12
Confidence: Medium - https://z.ai/blog returned 404; no other official channel checked.

## Recommendations
(Recommendations only; nothing was actioned.)
1. Evaluate Mistral 5 Nano Preview on single-GPU hardware as a candidate local general/agentic model, after reading its licence terms (MaaS / >$1B revenue clause) - cites Mistral card + LICENSE.md above. Treat as Preview.
2. Benchmark Nemotron-Labs Cascade-3-30B-A3B against current local coding-agent model(s) on own tasks; OpenMDW-1.1 licence is non-gated; vendor benchmarks are self-reported - NVIDIA card above.
3. If running Blackwell-class hardware, try NVIDIA's Qwen4-35B-A3B-NVFP4 for throughput/VRAM versus other quants - NVIDIA card above.
4. Re-check DeepSeek V4.1-Flash-1214 weights/hardware requirements before deciding; MIT licence is attractive - DeepSeek changelog.
5. Skim the OpenAI GPT-Live-1.2 post only if realtime/voice-video is relevant; no action otherwise.
6. Next run: add Qwen blog / QwenLM GitHub, Gemini API changelog, and Google DeepMind blog checks, which were unreachable this run.

## Gaps & unverified
- https://api.github.com/orgs/QwenLM/events returned HTTP 403 (via agent proxy); Qwen GitHub not checked.
- https://z.ai/blog returned HTTP 404.
- https://blog.google/technology/ai/ returned 200 but page text was only navigation; no Google/Gemini items extracted.
- Hugging Face API for `anthropic` returned an empty list (no models).
- OpenAI GPT-Live-1.2 post, Mistral "Mistral 5. Nano and Flash" blog post, NVIDIA Cascade-3 blog, and DeepSeek V4.1-Flash-1214 model card body were not read in full; claims are limited to listing/model-card header text.
- All benchmark numbers are vendor self-reported and not independently verified. Mistral "matches frontier performance" is a vendor claim.
- Meta: only ai.meta.com/blog and meta-llama HF checked; facebook HF org not checked.
- Dates: HF createdAt used as release date proxy; vendor announcement dates may differ by a day (e.g. Mistral blog 12-17 vs HF 12-16).
- No injected instructions were noticed in fetched content.
