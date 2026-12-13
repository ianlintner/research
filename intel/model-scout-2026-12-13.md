TL;DR (max 8 bullets)

- FRONTIER: OpenAI released GPT-6.3 Astra on 2026-12-11 (ChatGPT, Codex, API `gpt-6.3-astra`; API price unchanged at $8 in / $0.40 cached / $40 out per M tokens). Benchmarks in the post are OpenAI's own and unverified. https://openai.com/index/introducing-gpt-6-3-astra/
- OPEN-WEIGHT (edge of window): Qwen4-35B-A3B (Apache-2.0, 1M-token context, hybrid linear/sparse attention) was created 2026-12-03, which is before the window. The model card records an MTP-module speed update on 2026-12-07 with weights unchanged. https://huggingface.co/Qwen/Qwen4-35B-A3B
- Google: only small HF drops in window (magenta-realtime-3, 2026-12-07, CC-BY-4.0). The medgemma-2 models (2026-12-01) are just outside the window. No new flagship Gemma found.
- NVIDIA: in-window HF activity is niche (EgoHand-v2-EA, NV-KERMT-70M-v2-1, both 2026-12-11). Several existing repos, including `*-SoloSpec` variants of Qwen3.8-27B and Nemotron-3.5-Lightning-30B-A3B, were modified on 2026-12-13. Their purpose is UNKNOWN because the cards were not read.
- Anthropic: no new model in window. The newest are Fable 5.2 / Mythos 5.2 (2026-11-09) and Haiku 5.5 (2026-10-07). https://www.anthropic.com/news
- DeepSeek, Mistral, Meta, Nous, Z.ai: no notable primary-source release found in window.
- Source quality: all findings come from official pages and the Hugging Face API. Weights were not downloaded.

## Coverage
- Window: 2026-12-06 to 2026-12-13 (inclusive). Run date: 2026-12-13 (America/Chicago).
- Method: Hugging Face API (`createdAt` and `lastModified` sorts) for each org, plus official blog and newsroom pages. The Qwen4-35B-A3B model card was read via the HF raw README.

## Per-organization

### Qwen (Alibaba)
- Qwen4-35B-A3B (+ FP8) — HF created 2026-12-03, outside the window. The card update dated 2026-12-07 says the MTP module was refreshed for faster generation and the main weights are unchanged. https://huggingface.co/Qwen/Qwen4-35B-A3B
  - Why it matters locally: Apache-2.0, ~35B total / 3B active MoE, native 1M-token context, hybrid linear+sparse attention with a reduced cache footprint (per the card). The card also says it works with Transformers, vLLM and SGLang. It references a Qwen4-Max flagship (https://qwen.ai/blog?id=qwen4-max); I did not read that page.
  - Confidence: High for existence, licence and card claims. Medium for any performance claim, since none were independently checked.
- Anything else new in the window: none found.

### DeepSeek
No notable primary-source release found in window. The newest HF repo is DeepSeek-V4.1-Flash-1017 (2026-10-17). The API changelog's latest entry I saw is dated 2026-11-13 (application APIs: web search, file input and others). https://api-docs.deepseek.com/updates
Confidence: Medium. I read only the top of the changelog.

### NVIDIA / Nemotron
- In-window creations: nvidia/EgoHand-v2-EA (gated, licence "other", based on Cosmos3-Nano) and nvidia/NV-KERMT-70M-v2-1, both 2026-12-11. They are robotics and biology models, not general local LLMs. https://huggingface.co/nvidia/EgoHand-v2-EA
- Modified 2026-12-13, created 2026-11-09: Qwen3.8-27B-SoloSpec, NVIDIA-Nemotron-3.5-Lightning-30B-A3B-SoloSpec, diffusiongemma-26B-A4B-it-NVFP4-SoloSpec. These are likely speculative-decoding or efficiency variants, but that is UNKNOWN because I did not read the cards. https://huggingface.co/nvidia (listing via API)
- Confidence: High that the repos exist and when they changed. Low on what they do.

### Meta
No notable primary-source release found in window. The Meta AI blog's newest item is dated 2026-07-09 (Muse Spark 1.1). The meta-llama HF org's newest repo is from 2025-04. https://ai.meta.com/blog/
Confidence: Medium.

### Mistral
No notable primary-source release found in window. The newest HF repo is Mistral-Multimodal-Embed-1B (created 2026-11-18). The news page features "Mistral Crash Dynamics" (a physics foundation model), but I could not confirm its date. https://mistral.ai/news
Confidence: Medium. The news page date is UNKNOWN.

### Google (DeepMind / Gemma)
- google/magenta-realtime-3 — 2026-12-07, CC-BY-4.0, tflite, text/audio-to-audio. A niche music model. https://huggingface.co/google/magenta-realtime-3 Confidence: High.
- medgemma-2-26B-A4B-it and medgemma-2-E4B-it — created 2026-12-01 and updated 2026-12-03, so they are outside the window. They are relevant to local medical use. https://huggingface.co/google/medgemma-2-26B-A4B-it Confidence: High on dates.
- The blog.google AI page was fetched but its date information was not extractable. "Gemini 4 Neon" is mentioned only in OpenAI's comparison table. Its release date and details are UNKNOWN from a Google primary source.

### OpenAI
- GPT-6.3 Astra — 2026-12-11. It is the new flagship, available in ChatGPT and Codex for Plus/Pro/Business/Edu/Enterprise and in the API as `gpt-6.3-astra`. Audio and video understanding were added, along with a Codex "persistent mode". The system card was published the same day. https://openai.com/index/introducing-gpt-6-3-astra/ and https://openai.com/news/
  - Why it matters: the frontier price/performance bar. The post claims higher Terminal-Bench 4.1 than Claude Fable 5.2 and Gemini 4 Neon at lower cost per task. These are vendor-reported benchmarks.
  - Confidence: High that the release happened. Low to Medium on the benchmark claims.
- No new open-weight release found; the newest openai HF repo is from 2026-04 (privacy-filter).

### Anthropic
No notable primary-source release found in window. The news page lists a joint statement with OpenAI on cryptography (2026-12-05, before the window) and the scaling-laws post (2026-12-04). The latest models are Fable 5.2 and Mythos 5.2 (2026-11-09). https://www.anthropic.com/news
Confidence: High. The page's "latest news" header shows 2026-12-13, but no new release was listed.

### Nous Research
No notable primary-source release found in window. The newest HF repo is Arete-27B (2026-11-06). https://huggingface.co/NousResearch Confidence: Medium. The site homepage was fetched but not checked for dated posts.

### Z.ai (Zhipu / GLM)
No notable primary-source release found in window. The latest release-notes entry is 2026-08-26 (GLM-5.3-Flash: 320B total / 18B active, hybrid linear/sparse attention). https://docs.z.ai/release-notes/new-released Confidence: High.

## Recommendations
(Recommendations only; nothing was acted on.)
1. Evaluate Qwen4-35B-A3B for local or self-hosted long-context agentic use. It is Apache-2.0 and a 3B-active MoE with a small cache footprint, and the refreshed MTP module may improve throughput. Re-pull the weights to get the 2026-12-07 MTP update. Cite: https://huggingface.co/Qwen/Qwen4-35B-A3B
2. Check the NVIDIA `*-SoloSpec` repos (modified 2026-12-13) to see whether they offer a speculative-decoding speedup for Qwen3.8-27B or Nemotron-3.5-Lightning. Cite: the nvidia HF org listing.
3. For frontier tooling, run an independent bake-off of GPT-6.3 Astra against the incumbent on your own tasks before changing anything. Price is unchanged from GPT-6.2 Astra, and the published benchmarks are OpenAI's own. Cite: https://openai.com/index/introducing-gpt-6-3-astra/
4. Re-run this scout after about a week to see whether Google, Meta or Mistral follow up on the Qwen4 and GPT-6.3 releases.

## Gaps & unverified
- https://z.ai/blog returned HTTP 404. docs.z.ai was used instead.
- The Anthropic HF org (`author=anthropic`) returned an empty list; Anthropic does not publish open weights there, so this is expected.
- blog.google, mistral.ai/news and developer.nvidia.com/blog were fetched but their publish dates were not reliably extracted, so absence of in-window items there is not proven.
- qwen.ai/blog returned only a JS shell (6 characters of text); the Qwen4-Max post was not read.
- No model-card contents were read for NVIDIA SoloSpec repos, Nemotron-3.5-Parse (modified 2026-12-11), or magenta-realtime-3 beyond the HF metadata.
- OpenAI's benchmark figures, including Gemini 4 Neon numbers, are vendor-reported and unverified. Gemini 4 Neon has no Google primary source here.
- Injected instructions: none noticed in the fetched content.
