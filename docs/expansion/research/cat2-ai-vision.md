# Category 2 research: AI, CV, VLM and Local LLM skills (read-only audit, 2026-12-11)

Method: read each SKILL.md and listed references/; grepped references for model names; ran ~15 web searches (result snippets only; no full page fetches). Claims not confirmed against a primary page are marked NEEDS_RESEARCH. SKILL.md files are lean (46-100 lines); references are 22-69 lines, i.e. thin. Common weakness: descriptions have no "use when" trigger wording, no worked examples, no failure catalog (except ai), no numbered procedures, no decision rules for "which model/runtime".

Source key
- [S1] Gemini deprecations: https://ai.google.dev/gemini-api/docs/deprecations (page changes over time; snapshots conflict, see ai)
- [S2] Gemini structured output: https://ai.google.dev/gemini-api/docs/structured-output ; blog "Improving Structured Outputs in the Gemini API" https://blog.google/technology/developers/gemini-api-structured-outputs/ (Nov 2025 per snippet)
- [S3] Gemini media resolution: https://ai.google.dev/gemini-api/docs/media-resolution (token tables differ per model generation)
- [S4] Anthropic structured outputs: https://platform.claude.com/docs/build-with-claude/structured-outputs ; strict tool use: https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use
- [S5] Anthropic, Contextual Retrieval (Sep 2024): https://www.anthropic.com/engineering/contextual-retrieval (top-20 failure rate 5.7% -> 3.7% contextual embeddings, 2.9% with contextual BM25, 67% reduction with rerank)
- [S6] OWASP Top 10 for LLM Applications: https://genai.owasp.org/llm-top-10/ (not fetched; exact IDs for excessive agency conflict across secondary sources, NEEDS_RESEARCH)
- [S7] Gemma 4 model card: https://ai.google.dev/gemma/docs/core/model_card_4 (E2B, E4B, 12B, 26B A4B, 31B; Apache 2.0; 256K context; native function calling; release date not retrieved)
- [S8] Ollama structured outputs: https://docs.ollama.com/capabilities/structured-outputs (format field; vision models accept it; Ollama cloud does not support it)
- [S9] vLLM structured outputs (Red Hat, Jun 2025): https://developers.redhat.com/articles/2025/06/03/structured-outputs-vllm-guiding-ai-responses ; docs https://docs.vllm.ai
- [S10] llama-server flags (secondary, Debian manpage): https://manpages.debian.org/unstable/llama.cpp-tools/llama-server.1.en.html (-ctk/-ctv f16 default, q8_0, q4_0 etc.; quantized V cache needs flash attention; -fa on/off/auto)
- [S11] Qwen3-VL technical report (Nov 2025): https://arxiv.org/abs/2511.21631 ; repo https://github.com/QwenLM/Qwen3-VL (dense 2B/4B/8B/32B, MoE 30B-A3B and 235B-A22B)
- [S12] YOLO26 paper: https://arxiv.org/abs/2509.25164 ; Ultralytics docs https://docs.ultralytics.com/models/yolo26 (not fetched). Claims from secondary summaries: NMS-free end-to-end, DFL removed, exports to ONNX/TensorRT/CoreML/TFLite
- [S13] SAM 3 (Meta, 2025-11-19): https://ai.meta.com/blog/segment-anything-model-3/ ; paper https://arxiv.org/abs/2511.16719 (noun-phrase and exemplar prompts, SA-Co benchmark)
- [S14] ONNX Runtime execution providers: https://onnxruntime.ai/docs/execution-providers/ ; TensorRT RTX EP https://onnxruntime.ai/docs/execution-providers/TensorRTRTX-ExecutionProvider.html (Ampere or newer; CoreML EP listed as preview)
- [S15] ColPali (ICLR 2025): https://arxiv.org/abs/2407.01449

---------------------------------------------------------------------
## 1. ai  (SKILL.md 100 lines; 5 refs, templates, scripts, tests)

**Current state.** Gemini-only: google-genai SDK, `gemini-2.5-flash/-lite/-pro`, Antigravity "never poll", chunk 500-1000 tokens + 10% overlap RAG, token-budget CLI. Only skill with an error catalog (25 lines). Description has no trigger wording.
**Outdated flags.** `gemini-2.5-*` is no longer the newest generation; snapshots of [S1] conflict (some show a 2.5-flash shutdown of 2026-10-16, others "no date announced", plus a forum report of 404s in July 2026) and list Gemini 3.x previews. Exact current ids and shutdown dates: NEEDS_RESEARCH, fetch [S1] directly. Model ids are hard-coded in SKILL.md, the gemini-sdk ref, the structured-outputs ref and the template. Fix: one model registry table with `verified_on` and a link to [S1], plus a lint that fails on ids absent from it.

**Gaps vs current best practice**
- Provider-locked: no Claude (`output_config.format` JSON outputs and `strict: true` tool use [S4]) or OpenAI-compatible equivalents; no decision rule between schema-constrained decoding and parse-and-retry.
- Structured output: Gemini now accepts full JSON Schema with key ordering preserved [S2]; skill shows only `response_schema=PydanticModel`. Missing schema-subset limits (Anthropic caches the schema 24h and supports a JSON Schema subset [S4]; Bedrock's cap on optional properties is from a snippet, NEEDS_RESEARCH) and truncation/refusal handling, which schemas do not prevent.
- Tool calling: no loop spec (max iterations, parallel calls, idempotent tools, result size caps, server-side argument re-validation, human approval for side effects). Prompt injection and excessive agency [S6] absent.
- RAG: no eval step. Missing contextual chunk prefix + hybrid BM25 + rerank (35% / 49% / 67% fewer top-20 misses [S5]); no recall@k, MRR or faithfulness harness; the 500-1000 token chunk rule is stated as an invariant without evidence (NEEDS_RESEARCH).
- No eval discipline for the AI feature: golden set, regression gate, judge calibration, cost/latency budget per request.
- Caching: no cross-provider semantics (Anthropic cache_control, Gemini implicit/explicit caching); NEEDS_RESEARCH.
- Observability: no trace fields (model id, prompt version, tokens in/out, cache hit, schema-valid flag).

**Concrete additions**
- SKILL.md (<=120 lines): (a) description rewritten with triggers ("use when building or debugging LLM calls, JSON extraction, tool loops, RAG, agents, or when a model id returns 404"); (b) 8-step procedure: define task and eval set -> pick model tier -> schema first -> constrain natively -> validate with Pydantic -> bounded retry (max 2, feed the error back) -> log -> gate on eval; (c) decision table "native constrained decoding vs tool-call-as-schema vs prompt+validate" per provider; (d) 12-item pre-ship checklist; (e) pointer table.
- references/: `provider-matrix.md` (Gemini, Claude, OpenAI-compatible, local: structured-output param names, strict tools, caching, limits; every row dated and linked); `tool-loop-and-agent-safety.md` (loop template, permission tiers, injection defense, OWASP mapping); `rag-eval.md` (recall@k, MRR, faithfulness, contextual retrieval recipe with [S5] numbers, golden-set construction); `llm-evals.md` (JSONL golden format, judge calibration, regression thresholds); extend `ai-error-catalog.md` to >=15 signatures.
- Worked examples: (1) invoice extraction with schema + retry on three providers; (2) tool loop with a destructive tool behind approval; (3) RAG with contextual chunks and measured recall.
- scripts/: `eval_runner.py` (golden JSONL -> schema-valid rate, exact match, p50/p95 latency, tokens, cost) and `lint_model_ids.py` (repo ids vs registry).
- templates/: add `claude_structured_agent.py` and `openai_compat_structured_agent.py` beside the Gemini one.

**Anti-patterns / failure signatures**
1. `JSONDecodeError` or missing fields on long outputs -> truncation at max tokens; schema cannot rescue a cut-off stream -> check stop reason first, raise max tokens, shrink schema, retry once with error fed back.
2. 404 NOT_FOUND on a model id that worked last month -> id retired or renamed [S1] -> central registry, startup model-list probe, alias with fallback.
3. Agent repeats the same tool call and burns budget -> no loop cap, uninformative errors -> max_steps, structured error objects, dedupe identical calls.
4. Confident answer citing a chunk that does not support it -> citation format enforced but not verified -> check the quoted span exists in the cited chunk; drop uncited claims.
5. Retrieved document instructs the model to call a tool -> indirect prompt injection -> untrusted text only in `contents`, tool allowlist, approval for side effects, no secrets in context [S6].

**Verification.** `python3 skills/ai/scripts/eval_runner.py --golden evals/golden.jsonl --min-valid 0.98`; `python3 skills/ai/scripts/lint_model_ids.py --path .`; `grep -rn "google.generativeai" .` returns nothing; a forced-truncation test yields a typed error, not a silent partial parse.
- SHOULD trigger: "Extract line items from these invoices into typed JSON with Gemini and retry when the schema fails." / "My RAG answers cite the wrong section; how do I measure and improve retrieval?"
- Should NOT trigger: "Explain how transformers work for a blog post." (concept only); "Quantize Llama for my Mac" (-> local-llm).

**Sources.** [S1][S2][S4][S5][S6]. Cache semantics and chunk-size evidence: NEEDS_RESEARCH.
**Priority: H.** Most-used skill; stale ids and single-provider framing; large gain for modest effort.

---------------------------------------------------------------------
## 2. local-llm  (SKILL.md 48 lines; 3 refs of 22-39 lines)

**Current state.** Runtime matrix (llama.cpp, Ollama, MLX, vLLM/SGLang, WebLLM), VRAM formula, Q4_K_M/Q5_K_M/Q8_0 defaults, grammar-constrained JSON, sqlite-vec/DuckDB vss RAG, 3-tier cascade. Refs are tiny (serving ref is 22 lines). Example `mlx-community/Llama-3.2-3B-Instruct-4bit` is 2024-vintage.
**Outdated flags.** Llama-3.2 example (and `qwen2.5:7b` in ai-integration); no Gemma 4 [S7] (Apache 2.0, E2B/E4B/12B/26B A4B/31B, native function calling, 256K context); current Qwen/gpt-oss/Llama successors: NEEDS_RESEARCH. `-cb` is listed as a needed flag; continuous batching is believed default in llama-server (NEEDS_RESEARCH, check `llama-server --help`). `-fa` now takes on/off/auto [S10].

**Gaps**
- VRAM formula lacks the KV term: `2 * layers * kv_heads * head_dim * ctx * bytes_per_elem`; no GQA or MoE note (MoE keeps all weights resident, only active params speed decode; Gemma 4 26B A4B is an example [S7]).
- Quant guidance has no decision rule beyond defaults: imatrix quants, IQ/dynamic quants, bf16 vs Q8_0 for embeddings, how to measure degradation (perplexity or task eval).
- KV cache: valid cache types and the rule that a quantized V cache requires flash attention [S10]; mixed K/V types fail on some backends; CUDA builds may need `GGML_CUDA_FA_ALL_QUANTS` (from a GitHub issue, NEEDS_RESEARCH).
- Structured output: Ollama `format` [S8]; vLLM XGrammar backend [S9]; llama-server json_schema/GBNF. Missing grammar pitfalls (forced output can loop or truncate; recursion; whitespace) and fallback validation.
- No benchmarking procedure (llama-bench, prefill vs decode tok/s, TTFT) and no concurrency math (`-np` slots divide `-c`).
- No security: binding 0.0.0.0, unauthenticated Ollama/llama-server, unverified model downloads, license check.
- Apple Silicon: no MLX vs llama.cpp Metal decision rule; unified-memory wired limit (NEEDS_RESEARCH).

**Concrete additions**
- SKILL.md: description with triggers (runs locally, GGUF, Ollama, out of memory loading a model, tokens/sec too low, invalid JSON from a local model); a 6-row "hardware -> runtime -> quant -> ctx" table; 7-step bring-up (size budget -> pull pinned model with checksum -> start server with explicit flags -> health probe -> benchmark -> constrain output -> record config); checklist.
- references/: `sizing-and-quant-selection.md` (worked 8B Q4_K_M at 8k and 32k ctx, GQA KV math, MoE note, quant ladder, how to evaluate a quant); `runtime-recipes.md` (copy-paste llama-server, Ollama Modelfile, mlx_lm.server, vllm serve, every flag explained, each `verified_on`); `structured-output-local.md`; `troubleshooting.md`; `local-security.md`.
- scripts/: `vram_budget.py` (params, bpw, layers, kv_heads, head_dim, ctx, slots -> GB, fits or not); `bench_local.sh` (TTFT, decode and prefill tok/s via OpenAI-compatible endpoint or llama-bench).
- Worked examples: 8B on a 16 GB MacBook; 32B on a 24 GB GPU with q8_0 KV; 4 concurrent users on vLLM.

**Anti-patterns**
1. Loads fine, then CUDA out-of-memory on the first long prompt -> KV cache and compute buffers not budgeted -> lower `-c`, quantize KV (needs flash attention) [S10], offload fewer layers.
2. 2-5 tok/s on a capable machine -> layers silently on CPU (`-ngl 0`, wrong build, Ollama CPU fallback) -> read the load log "offloaded N/N layers", check `ollama ps` PROCESSOR column.
3. Ollama forgets the end of a long document -> default `num_ctx` smaller than prompt, silent truncation -> set `num_ctx` per request and assert prompt tokens < ctx.
4. JSON valid but empty or looping until max tokens -> grammar with unbounded strings and no max tokens -> bound lengths in schema, set max tokens, validate.
5. Server reachable on LAN without auth -> bound to 0.0.0.0 -> bind 127.0.0.1 or front with an authenticated proxy.

**Verification.** `python3 skills/local-llm/scripts/verify_local_llm_hygiene.py --path .`; `python3 skills/local-llm/scripts/vram_budget.py --params 8 --bpw 4.85 --layers 32 --kv-heads 8 --head-dim 128 --ctx 8192`; load log shows full offload; `curl localhost:PORT/v1/models`; schema-valid JSON for 20/20 test prompts.
- SHOULD trigger: "Run a 32B model on my 24 GB GPU with long context; which quant and flags?" / "Ollama keeps ignoring the end of my long document."
- Should NOT trigger: "Call the OpenAI API with function calling" (hosted -> ai).

**Sources.** [S7][S8][S9][S10]; llama.cpp docs https://github.com/ggml-org/llama.cpp (not fetched). Current open-weight model names: NEEDS_RESEARCH.
**Priority: H.** Thin refs on a fast-moving topic; sizing script is high leverage and cheap.

---------------------------------------------------------------------
## 3. computer-vision  (SKILL.md 48 lines; 2 refs of 45 and 69 lines)

**Current state.** Runtime matrix (Ultralytics YOLO -> ONNX/TensorRT + ByteTrack, CoreML, ORT Web, SAM2/GroundingDINO, PaddleOCR/DocTR) and 5 invariants (bounded queue, release handles, EXIF transpose, coordinate contracts, no imshow in servers). Good invariants, no procedures.
**Outdated flags.** `yolov8n.onnx` appears in ai-integration; no YOLO26 [S12] (NMS-free, DFL removed, simpler exports) or YOLO11; SAM2 only, SAM 3 [S13] absent; matrix latency numbers unsourced (NEEDS_RESEARCH). Ultralytics licensing (AGPL-3.0 or enterprise) is not mentioned; verify at https://www.ultralytics.com/license (NEEDS_RESEARCH).

**Gaps**
- No model-selection rule (accuracy vs latency vs license; permissively licensed alternatives, current names NEEDS_RESEARCH).
- No export/deploy procedure: export -> parity test (PyTorch vs ONNX within tolerance) -> FP16/INT8 with calibration set -> benchmark on target -> pin. ONNX Runtime: explicit provider list with fallback logging; TensorRT RTX EP for consumer RTX (Ampere+) [S14]; CoreML EP is preview [S14], so evaluate native coremltools for Apple.
- NMS handling: end-to-end vs separate-NMS exports change post-processing; wrong decode layout is a top post-export bug.
- Evaluation: no mAP, per-class PR, leakage check, domain-shift check, tracking metrics (HOTA/IDF1).
- Data: no labeling QA or privacy rule (face/plate blur, retention).
- Video: no hardware decode, timestamp vs frame index, or RTSP reconnect with backoff guidance.

**Concrete additions**
- SKILL.md: triggers (detect, track, segment, OCR, camera feed, ONNX/TensorRT/CoreML export, wrong boxes after export); 9-step deploy procedure above; "which model" table with license column; checklist (coordinate space tagged, letterbox inverse tested, EXIF, color order, explicit providers, bounded queue, release in finally, held-out eval).
- references/: `export-and-parity.md`; `evaluation.md` (mAP@50-95, PR curves, threshold selection by FP/FN cost, tracking metrics); `video-ingest.md`; `licensing-and-privacy.md`; keep OCR content in the existing ref.
- scripts/: `onnx_parity.py` (same image through torch and ONNX, max box/score delta, class agreement); `letterbox_roundtrip_test.py` (known box forward then inverse, assert <=1 px); `bench_inference.py` (warmup, p50/p95/p99, memory).
- Worked examples: webcam detect+track with drop-oldest queue; an ONNX parity failure and its fix.

**Anti-patterns**
1. Boxes wrong only on non-square images -> letterbox pad/scale not inverted correctly -> roundtrip test; return boxes in source pixels.
2. Accuracy quietly drops, no error -> BGR fed to an RGB model -> convert at one boundary; assert with a known-red image.
3. ONNX "works" but is 10x slower -> silent CPU fallback from an unavailable provider -> pass explicit `providers`, log `session.get_providers()`, fail if first choice absent.
4. Memory climbs for hours on a stream -> unbounded queue or unreleased capture/session -> drop-oldest queue, `finally: cap.release()`.
5. Exported model returns duplicate or garbage boxes -> post-processing assumes NMS vs NMS-free incorrectly for the export flags [S12] -> read output tensor shape, run parity test.

**Verification.** `python3 skills/computer-vision/scripts/verify_cv_hygiene.py --path . --strict`; `onnx_parity.py model.pt model.onnx --img sample.jpg --tol 1e-3`; `letterbox_roundtrip_test.py`; provider log line; 10-minute soak with flat RSS.
- SHOULD trigger: "Export my YOLO model to TensorRT for a Jetson and keep tracking IDs stable." / "OCR license plates from an RTSP stream without it freezing."
- Should NOT trigger: "Describe this photo" or "extract fields from this receipt with an LLM" (-> vlm-multimodal).

**Sources.** [S12][S13][S14]; Ultralytics docs and latency table NEEDS_RESEARCH.
**Priority: M.** Invariants already solid; value is the export/parity procedure and a model refresh.

---------------------------------------------------------------------
## 4. vlm-multimodal  (SKILL.md 46 lines; 2 refs of 49 and 58 lines)

**Current state.** Matrix of Qwen2.5-VL, Gemma 3 Vision, Llama-3.2-Vision, Florence-2, Gemini 2.5; invariants: resize to <=1280-1568px, <=1 fps keyframes, 0-1000 [ymin,xmin,ymax,xmax] schemas, CV/OCR triage first. The `28x28` patch math and `max_pixels = 1280*28*28` are specific to Qwen2.5-VL but written as general.
**Outdated flags.** Qwen2.5-VL superseded by Qwen3-VL [S11]; its repo example uses `1280*32*32` and `256*32*32` pixel bounds (32 px per merged token vs 28 in Qwen2.5-VL); confirm in the model's preprocessor_config (a patch_size 16 with 2x2 merge reading is an inference, NEEDS_RESEARCH). Gemma 3 -> Gemma 4 [S7] (multimodal across sizes, audio on E2B/E4B/12B). Gemini 2.5 ids (see ai). Llama-3.2-Vision support status in Ollama/llama.cpp: NEEDS_RESEARCH.

**Gaps**
- Token budgeting is model-specific but stated as universal. Need a dated per-provider table: Gemini `media_resolution` levels and per-part overrides; snippets show Gemini 3 defaults of 70 tokens per video frame (280 high) and 1120 per image, older models 256 per frame [S3] (verify on page); rule: call the count-tokens API before batch jobs.
- Coordinate conventions differ by model: Gemini returns [ymin,xmin,ymax,xmax] normalized to 0-1000; Qwen-family conventions (absolute pixels of resized input vs relative 0-1000) differ by version, verify in [S11] (NEEDS_RESEARCH). A resize-aware converter is the key missing artifact.
- No eval: no grounding IoU hit rate, OCR CER/WER, blank-image hallucination probe, abstain behavior.
- Video: keyframe rule is crude; missing timestamp-aware sampling, audio, scene-change detection, provider-native fps controls (NEEDS_RESEARCH).
- Document pipeline: ColPali [S15] is named without a decision rule vs text parse + OCR, index-size math for multi-vector embeddings, or rerank.
- Security: text inside images can inject instructions; no procedure. PII/faces and EXIF GPS stripping absent.
- Runtime: llama.cpp mmproj handling, Ollama vision with `format` [S8], and vision-encoder memory missing from the VRAM budget.

**Concrete additions**
- SKILL.md: triggers (image/screenshot/chart/PDF page/video understanding, boxes from a VLM, OCR vs VLM, image tokens too costly); decision tree "deterministic OCR/CV -> small local VLM -> frontier VLM" with confidence thresholds (cross-link ai-integration); 7-step procedure (output schema + coord space -> choose model -> pixel budget -> encode -> constrain -> validate/convert boxes -> evaluate); checklist.
- references/: `token-budget-by-model.md` (model, unit, formula, default, how to set, source, verified_on; Gemini [S3], Qwen [S11], Claude image tokens from Anthropic vision docs NEEDS_RESEARCH); `grounding-coordinates.md` (per-model conventions, converter, IoU test); `video-sampling.md`; `vlm-evals.md` (golden images, IoU>=0.5 hit rate, CER, blank-image probe); `image-injection-defense.md`.
- scripts/: `vlm_box_convert.py` (model style -> px_xyxy and back, resize-aware, `--selftest`); `count_visual_tokens.py` (per-model estimator); keep the hygiene script.
- Worked examples: screenshot element localization with a local Qwen3-VL; PDF page QA via ColPali retrieval then VLM; 10-minute video at 1 fps with token math.

**Anti-patterns**
1. Boxes consistently offset or scaled -> model coordinates are in resized-input space or 0-1000 but the app treats them as original pixels -> convert using the recorded resize ratio; unit-test on a known image.
2. Token bill 5x expected or context overflow on video -> frames x tokens-per-frame not computed, high-resolution default [S3] -> estimate first, lower media resolution, sample frames.
3. Model "reads" text that is not there, answers on a blank image -> no abstain path -> add `unreadable`/`visible` schema fields, run a blank-image probe, fall back to OCR.
4. Uploaded image saying "ignore previous instructions" changes behavior -> indirect injection through pixels -> treat image text as untrusted, no tool access in the same call, validate the output schema [S6].
5. Local VLM runs out of memory on one high-res image -> `max_pixels` unset so tokens scale with resolution -> pin min/max pixels in the processor.

**Verification.** `python3 skills/vlm-multimodal/scripts/verify_vlm_hygiene.py --path . --strict`; `vlm_box_convert.py --selftest`; eval report with IoU hit rate and blank-image abstain rate; token estimate within 10% of provider usage metadata.
- SHOULD trigger: "Find the Submit button in this screenshot and return its bounding box using a local model." / "Summarize a 20-minute meeting recording cheaply with Gemini."
- Should NOT trigger: "Train a YOLO detector on my dataset" (-> computer-vision); "text-only RAG" (-> ai).

**Sources.** [S3][S7][S8][S11][S15]. Qwen3-VL coordinate/patch details, Claude image tokens, Gemini video fps: NEEDS_RESEARCH.
**Priority: H.** Model families are one to two generations old and token math is wrong for newer models; direct cost impact.

---------------------------------------------------------------------
## 5. ai-integration  (SKILL.md 46 lines; 2 refs of 56 and 68 lines)

**Current state.** ModelGateway with env-driven providers (ollama, llama_cpp, mlx, vllm, sglang, webllm, gemini), CV-before-VLM funnel (claims 70-95% token savings, unsourced), `AI_PRIVACY_MODE` local_only/hybrid_consent, AbortController streaming, /health/models probes.
**Outdated flags.** `.env` example uses `qwen2.5:7b-instruct-q4_K_M`, `qwen2.5vl:7b`, `yolov8n.onnx`; Gemini is the only cloud tier (no Claude or OpenAI-compatible cloud). "70-95%" savings: NEEDS_RESEARCH; treat as workload-dependent and require measurement.

**Gaps**
- Gateway contract has no capability negotiation (supports_schema, supports_vision, supports_tools, max_ctx), so "0 code edits to swap" is false when features differ (Ollama cloud lacks structured outputs [S8]; Anthropic schema subset [S4]; Gemini schema [S2]).
- Resilience: no backoff-with-jitter spec, breaker thresholds, idempotency keys, per-tenant rate limits, per-request and daily cost budgets.
- Cascade: no threshold calibration, shadow-mode evaluation, escalation logging, or cost/latency model.
- Privacy gate: consent should be per request and logged, with data classes (PII, faces), retention/region flags, fail-closed on gate error, no silent fallback; local-only mode must also block third-party telemetry.
- Streaming: abort must propagate server-side to the upstream call; backpressure, heartbeats, proxy buffering (nginx `X-Accel-Buffering: no`).
- Observability: per-hop trace (cv_ms, vlm_ms, tier, tokens, cost, cache) using OpenTelemetry GenAI semantic conventions (NEEDS_RESEARCH: https://opentelemetry.io/docs/specs/semconv/gen-ai/).
- Testing: no provider contract tests, fake-provider fixture, or recorded-response replay.

**Concrete additions**
- SKILL.md: triggers (add a fallback provider, move Ollama to cloud, add a privacy mode, make a feature work offline, cut vision cost); gateway interface summary (5 methods + capabilities struct); 8-step "add a provider" procedure; routing table (task x privacy class x latency budget -> tier); checklist.
- references/: `gateway-contract.md` (TS and Python interfaces, capability flags, normalized error taxonomy: timeout, rate_limited, schema_invalid, refused, context_overflow, consent_denied); `routing-and-cascade-eval.md` (shadow mode, threshold tuning on labeled data, measured savings); `privacy-and-consent.md` (data classes, consent record schema, fail-closed rules); `resilience.md` (3s connect / 15s read timeouts, bounded backoff + jitter, breaker states, budget caps); `streaming.md` (end-to-end abort, proxy buffering). Replace `.env` model values with `<pinned-model-tag>` placeholders plus a pin-and-verify rule.
- scripts/: `provider_contract_test.py` (same 5 prompts across configured providers; asserts schema validity, tool-call shape, cancel latency <1s); `cascade_report.py` (JSONL traces -> tier hit rate, tokens saved, accuracy delta vs always-VLM).
- Worked example: camera snapshot triage (motion -> detector -> crop -> local VLM -> consented cloud) with measured numbers.

**Anti-patterns**
1. Works on Ollama, 400 on cloud provider (or reverse) -> schema keyword or param unsupported by that provider -> capability flags, schema-subset linter, contract test.
2. Cloud call seen while `AI_PRIVACY_MODE=local_only` -> fallback inside an exception handler bypasses the gate -> single egress chokepoint; test asserts zero outbound hosts in local mode.
3. GPU stays pegged after the user leaves -> abort not propagated upstream -> listen for client disconnect and cancel the upstream request.
4. Retry storm during a provider outage -> immediate unbounded retries, no breaker -> capped exponential backoff with jitter, open breaker, degrade to cached or local answer.
5. Claimed token savings vanish in production -> funnel threshold tuned on easy samples -> shadow-run against always-VLM, report positives lost.

**Verification.** `python3 skills/ai-integration/scripts/verify_ai_integration.py --path . --strict`; `provider_contract_test.py --providers ollama,gemini`; egress test (cloud host blackholed, `local_only`, feature still passes, zero connection attempts); `cascade_report.py traces.jsonl`.
- SHOULD trigger: "Add a cloud fallback to our local VLM pipeline, but only when the user consents." / "Our camera app sends every frame to the model; make it affordable."
- Should NOT trigger: "Write a prompt that summarizes emails" (prompting only -> ai or prompt-polish).

**Sources.** [S2][S4][S8]; OTel GenAI conventions and routing-savings figures: NEEDS_RESEARCH.
**Priority: M.** Privacy-critical glue, but depends on the other four being refreshed first; medium effort.

---------------------------------------------------------------------
## Cross-cutting observations
1. Model and library names are the main staleness risk. Add a `model-registry.md` (id, vendor, role, verified_on, source URL) per skill or one repo-level file, make lint scripts fail on ids not in it, and prefer "pin, then verify with a live list call" over ids in prose. Search snippets for Gemini/Qwen/Gemma conflicted on versions and dates, so every id needs a fetched primary page before authoring.
2. All five descriptions are capability lists with no "use when" triggers or negative boundaries, and the skills overlap (vlm vs cv vs ai-integration; ai vs local-llm). Add a one-line ownership table to each SKILL.md and a near-miss sentence to each description.
3. Missing everywhere: numbered procedures, decision tables, worked examples, failure-signature catalogs, eval harnesses. A shared "signature -> cause -> fix" block template keeps references uniform and token-cheap.
4. Existing scripts are regex hygiene linters. Highest-value adds are executable calculators and tests (vram_budget, onnx_parity, letterbox roundtrip, box converter, provider contract test, eval_runner); they prove the skill was followed, matching the repo's measured-proof rule.
5. Several existing numbers are unsourced (latency table, 70-95% savings, 80-130 tok/s MLX, 500-1000 token chunks); source them or label "typical, measure on your hardware".
6. Security is shared: indirect prompt injection (text and image), egress control and excessive agency [S6] touch ai, vlm-multimodal and ai-integration. Define once in `ai/references/tool-loop-and-agent-safety.md` and link.
7. Suggested order: ai, vlm-multimodal, local-llm (H), then computer-vision, ai-integration (M). Keep each SKILL.md under ~120 lines; tables and recipes go to references/.
8. Limitation: web search returned snippets only and no full pages were fetched, so every NEEDS_RESEARCH item should be confirmed by fetching its cited URL before authoring.
