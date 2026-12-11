# Category 4 research: Media, MCP, Backend, APIs & Local-First Data
Date of research: 2026-12-11. Repo: <repo>/skills (read-only).
Skills: video-editing, browser-media-wasm, mcp-engineering, local-first-data, backend, fullstack, api-design, database, data-pipelines.

## Verified "current state" facts used below (all fetched 2026-12-11)
- MCP: current spec revision is 2026-07-28 (stateless; no initialize handshake, no Mcp-Session-Id, no GET stream, no SSE resumability; server/discover; MRTR; tasks moved to extension; Roots/Sampling/Logging deprecated; HTTP+SSE transport Deprecated; DCR deprecated in favor of Client ID Metadata Documents). Prior revision 2025-11-25. [S1][S2][S3]
- RFC 9457 (July 2023) obsoletes RFC 7807. [S5]
- Idempotency-Key header is still an Internet-Draft (draft-ietf-httpapi-idempotency-key-header-09, 2026-11-21), not an RFC. Value is an RFC 9651 Structured Field String (quoted). 409 = in-flight retry, 422 = key reused with different payload, 400 = missing. [S6]
- OpenAPI latest is 3.2.1 (2026-09-10): QUERY method (RFC 10008), additionalOperations, streaming/SSE media types, querystring param location, $self. [S7]
- PostgreSQL: 19 GA 2026-11-19; 18.7, 17.12, 16.16, 15.20 supported; 14 EOL 2026-11-12. [S8] PG18: AIO, uuidv7(), virtual generated cols (default), NOT NULL ... NOT VALID, skip scan, OAuth auth. [S9]
- SQLite WAL-reset corruption bug affects 3.7.0 through 3.51.2; fixed 3.51.3 (2026-03-13), backports 3.44.6, 3.50.7. [S10] SQLite-wasm: opfs-sahpool (3.43+) needs no COOP/COEP; "opfs" VFS needs COOP/COEP + Worker; opfs-wl added 3.53.0. [S11]
- DuckDB 2.0.0 LTS "Cinnamon Teal" released Oct 2026 (new default file format unreadable by <2.0; quack client/server protocol; PEG parser; supported to at least Oct 2027); 1.5 supported to Mar 2027. [S12]
- FFmpeg latest major 9.1 (2026-11-20); 8.1.4, 8.0.4, 7.1.6 point releases exist. [S13]
- Browser storage: best-effort vs persistent, navigator.storage.persist()/estimate(), Safari 7-day script-data eviction under ITP, whole-origin eviction. [S14]

---------------------------------------------------------------------
## 1. video-editing  (102-line SKILL.md; refs: audio-sync-and-ducking, awesome-claude-styles-catalog, easing-curves-and-motion, ffmpeg-streaming-pipeline; scripts: verify_video_spec, generate_easing_lookup, audio_silence_validator; tests)
**Current state.** Style-centric ("17 Awesome Claude styles", Swiss HUD brackets) with one Python->FFmpeg rawvideo recipe. Pipeline reference uses `stderr=PIPE` never drained, no `-movflags +faststart`, no color-range/colorspace tagging, no loudness target. Philosophy hard-codes -6.5dB ducking and 128 BPM; presented as law, not as defaults.
**Concrete defect (verify and fix):** SKILL.md recipe, bottom-right HUD bracket: `draw.line([(x1 - 14, y1), (x1, y1), (x1 - 14, y1)])` should end at `(x1, y1 - 14)`; the bracket draws a flat line, not an L. [measured by reading source; not executed]
**Gaps.**
- No decision tree for tool choice (Python raw pipe vs FFmpeg filtergraph vs Remotion/HTML-capture vs WebCodecs in-browser). The skill assumes one path.
- No ffmpeg CLI fundamentals: stream mapping (-map), -ss before/after -i (seek accuracy), -vsync/-fps_mode, cfr vs vfr, timebase, -movflags +faststart, -tag:v hvc1 for Apple, color tagging (-colorspace/-color_primaries/-color_trc/-color_range bt709 tv) for rgb24->yuv420p conversions.
- Audio: no EBU R128 / loudnorm two-pass procedure (target I=-16 LUFS stereo web/-14 streaming, TP -1.5 dBTP); sidechain ducking given as dB constants but not as an `sidechaincompress` filter recipe. NEEDS_RESEARCH: exact loudness targets per platform (platform specs change); cite FFmpeg filters doc for loudnorm/sidechaincompress. [S13 for versions only]
- Pipe deadlock: parent writes stdin while FFmpeg writes stderr; unread stderr pipe fills (~64 KB) and both block.
- No accessibility/delivery: captions (WebVTT/SRT burn-in vs sidecar), reduced-motion/photosensitivity (flash <3/s, WCAG 2.3.1), poster frame, thumbnails.
- No frame-accurate verification (ffprobe -count_frames, -show_entries stream=nb_read_frames,r_frame_rate,avg_frame_rate,duration).
**Concrete additions.**
- SKILL.md (+~25 lines): "Pick the renderer" decision table; "Delivery checklist" (10 items); "Never" list (undrained stderr, `-shortest` with silent pad, shell=True with user paths). Fix bracket bug. Move 128 BPM/-6.5 dB to "defaults, override from brief".
- references/ffmpeg-delivery-cookbook.md (new): H.264/yuv420p+faststart, H.265 hvc1, VP9/AV1 web, ProRes mezzanine, GIF palette (palettegen/paletteuse), concat demuxer vs filter, seek/trim recipes, two-pass loudnorm, sidechaincompress, subtitles, hardware encoders (videotoolbox/nvenc) with software fallback. Each with a worked command and expected ffprobe output.
- references/frame-accurate-sync.md: audio sample-rate/fps rational math (48000/30 = 1600 samples/frame; 29.97 = 30000/1001), drift budget, timecode.
- references/ffmpeg-streaming-pipeline.md edit: drain stderr in a thread (or `stderr=subprocess.DEVNULL` + `-loglevel error -progress pipe:2` to file), use `with Popen`, check `returncode`, handle BrokenPipeError, add `-movflags +faststart`, `-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv` plus `-vf scale=out_color_matrix=bt709:out_range=tv`. 
- scripts/: extend verify_video_spec.py with `--loudness` (ffmpeg ebur128 summary parse), `--faststart` (moov before mdat check), `--cfr`, and freeze/black-frame detection (blackdetect/freezedetect).
**Anti-patterns.**
- Hang at ~64 KB of encoded output, ffmpeg 0% CPU -> stderr pipe unread -> drain in thread / redirect to file.
- Audio drifts 1-2 frames over 3 min -> fps 29.97 treated as 30 or float seconds accumulated -> use rational timebase, derive frames from sample counts.
- Washed-out/crushed colors on QuickTime/web -> rgb24->yuv420p without matrix/range tags -> explicit bt709 tv-range tagging.
- File won't start streaming until fully downloaded -> moov at end -> `-movflags +faststart`.
- Output stops early/clipped audio -> `-shortest` with audio shorter than video -> pad with apad or compute duration explicitly.
**Verification.** `ffprobe -v error -show_entries stream=codec_name,pix_fmt,r_frame_rate,color_space,nb_read_frames -count_frames -of json out.mp4`; `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -` (I and TP within target); `python3 skills/video-editing/scripts/verify_video_spec.py --strict`; moov-before-mdat check; nb_read_frames == round(duration*fps).
Should trigger: (1) "Render a 20-second kinetic typography promo from Python and mux with my voiceover, normalize audio." (2) "My PIL->ffmpeg pipe freezes after a few seconds."  Near-miss: "Write a React hover animation for a button" (-> web-ui/ui, not video).
**Sources.** S13 FFmpeg download page (versions, 2026-12). Python subprocess pipe-deadlock behavior: Python docs `subprocess` "Popen.wait/communicate" warning, NEEDS_RESEARCH (not fetched). FFmpeg filter docs (loudnorm, sidechaincompress, ebur128): https://ffmpeg.org/ffmpeg-filters.html NEEDS_RESEARCH (not fetched this session). WCAG 2.3.1 three-flashes: https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold NEEDS_RESEARCH (not fetched).
**Priority: M.** Real defects (bug, deadlock, color tagging) are cheap to fix; domain narrower than the others.

---------------------------------------------------------------------
## 2. browser-media-wasm  (73 lines; refs: canvas-worker-and-objecturl-lifecycle (30 lines); scripts: verify_media_wasm_hygiene)
**Current state.** Solid core invariants (revoke URLs, terminate workers, magic bytes). Reference is 30 lines; no WebCodecs, no WebGPU, no OPFS handoff, no worker pool, no COOP/COEP guidance beyond a clause. Example sends `file` via postMessage (structured clone of File is cheap/by reference, but the 50 MB cap is a magic number).
**Gaps vs current practice.**
- WebCodecs (VideoEncoder/Decoder, AudioEncoder; available in dedicated workers) is the modern path for in-browser video; skill still routes to FFmpeg.wasm. Needs a decision rule: WebCodecs (hardware, fast, codec support varies by device) vs ffmpeg.wasm (universal, single-thread without SAB, ~30 MB wasm). [S15]
- `VideoFrame`/`AudioData` must be `.close()`d; encoder `close()` is permanent, `reset()` reusable; backpressure via `encodeQueueSize`. Not mentioned. [S15]
- `isConfigSupported()` probing + fully specified codec strings (`avc1.4d0034`, not `h264`). [S15]
- Cross-origin isolation: SharedArrayBuffer (multi-thread wasm) requires COOP `same-origin` + COEP `require-corp`; sqlite-wasm "opfs" VFS needs it, "opfs-sahpool" does not. [S11]
- `createImageBitmap` + `transferControlToOffscreen` + `OffscreenCanvas.convertToBlob`; `ImageBitmap.close()`.
- Streams: `file.stream()` + `TransformStream` + `FileSystemWritableFileStream` for >RAM outputs; Blob URLs for 1 GB outputs are a memory trap.
- Image-bomb caps are by file size; need decode-dimension guard before decode (read header W x H) and `decode()` budget.
- Worker lifecycle: pool sizing `navigator.hardwareConcurrency - 1`, transferables, error boundaries, `AbortSignal` into worker via message.
**Concrete additions.**
- SKILL.md: "Pick the engine" table (Canvas2D / OffscreenCanvas worker / WebCodecs / WebGPU / wasm / ffmpeg.wasm / pdf.js worker) with threshold rules (e.g. >2 MP or >50 ms main-thread task -> worker); "Release checklist" (every `createObjectURL`, `VideoFrame`, `ImageBitmap`, `AudioContext`, `Worker`, `FileSystemSyncAccessHandle` has a named owner and a close site).
- references/webcodecs-pipeline.md: demux (mp4box.js/Mediabunny NEEDS_RESEARCH which is maintained in 2026) -> VideoDecoder -> canvas/VideoFrame -> VideoEncoder -> muxer; backpressure loop on `encodeQueueSize`; keyframe cadence; error recovery; Safari/Firefox fallback tree.
- references/wasm-loading-and-isolation.md: `WebAssembly.compileStreaming`, caching `Module` in IndexedDB, SIMD/threads feature detection (`wasm-feature-detect` NEEDS_RESEARCH), COOP/COEP headers incl. `credentialless` COEP option NEEDS_RESEARCH.
- references/large-file-streaming.md: OPFS temp file + `createWritable()`, `showSaveFilePicker` fallbacks.
- scripts/verify_media_wasm_hygiene.py: add rules `VIDEOFRAME-NOT-CLOSED`, `IMAGEBITMAP-NOT-CLOSED`, `AUDIOCTX-NOT-CLOSED`, `WORKER-NO-TERMINATE-ON-ERROR`, `SAB-WITHOUT-ISOLATION-HEADERS`.
**Anti-patterns.**
- Tab memory climbs, GPU process crashes on long encodes -> `VideoFrame` not closed -> `frame.close()` immediately after `encode()`.
- `DOMException: NotSupportedError` on `configure()` -> short codec string / unsupported profile -> `isConfigSupported` + fully specified string + fallback.
- `ReferenceError: SharedArrayBuffer is not defined` in prod only -> missing COOP/COEP on host -> set headers or choose sahpool/single-thread build.
- UI jank during progress -> postMessage per frame -> throttle >=100 ms (already in ref) and coalesce.
- 1 GB export crashes -> whole output in a Blob -> stream to OPFS/FileSystemWritableStream.
**Verification.** `python3 skills/browser-media-wasm/scripts/verify_media_wasm_hygiene.py --path . --strict`; Chrome DevTools Memory heap snapshot before/after 20 conversions (detached Blob/VideoFrame counts flat); `self.crossOriginIsolated === true` in console when SAB used; Playwright test asserting Worker count returns to 0 after cancel.
Should trigger: (1) "Compress user-selected videos in the browser without uploading them." (2) "OffscreenCanvas worker resizing 40 photos keeps leaking memory." Near-miss: "Transcode a video on my server with ffmpeg" (-> video-editing/devops).
**Sources.** S15 MDN WebCodecs API (accessed 2026-12-11); S11 SQLite wasm persistence doc (accessed 2026-12-11). COOP/COEP details NEEDS_RESEARCH (web.dev/MDN not fetched).
**Priority: H.** Reference is 30 lines for a high-hazard domain; WebCodecs rule is the biggest missing decision.

---------------------------------------------------------------------
## 3. mcp-engineering  (62 lines; ref: mcp-transport-and-sandboxing (31 lines); script verify_mcp_hygiene)
**Current state.** Hardening-only (path sandbox, spawn, stderr logging, isError). **Outdated against current spec (2026-07-28):** names "SSE" as a transport option (HTTP+SSE is now Deprecated); implies connection/session lifecycle (spec removed initialize handshake and Mcp-Session-Id); no auth section at all; no mention of Origin validation / DNS rebinding; no tool-annotation, outputSchema/structuredContent, MRTR, discover, ttlMs/cacheScope. Path sandbox example is good but TOCTOU between realpath and open is not noted, and `startsWith(realRoot + sep)` fails on Windows case-insensitivity (NEEDS_RESEARCH to confirm approach: use `path.relative` and reject `..`).
**Gaps (all sourced to S1-S4).**
- Version targeting: declare supported versions via `server/discover`; every request carries `io.modelcontextprotocol/protocolVersion` in `_meta` and `MCP-Protocol-Version` header must match, else 400 `HeaderMismatch` (-32020); unsupported -> `UnsupportedProtocolVersionError`. Compat: modern first, fall back to initialize on legacy servers.
- Streamable HTTP: single POST endpoint; response is JSON or per-request SSE; closing stream = cancel; GET/DELETE -> 405; `Mcp-Method`/`Mcp-Name` headers required; `Origin` validation MUST (403 on bad Origin); bind 127.0.0.1 locally; `X-Accel-Buffering: no`.
- Server-to-client asks via MRTR (`resultType:"input_required"`, `inputRequests`, `requestState` retry with new JSON-RPC id) instead of server-sent requests; roots/sampling/logging deprecated.
- Stateless design: explicit handles (opaque, authorized per call, bounded lifetime, documented expiry) instead of per-connection state. `tools/list` MUST NOT vary per connection (may vary by auth); deterministic order; `ttlMs`/`cacheScope`.
- Auth (HTTP only): server is an OAuth 2.1 resource server; MUST implement RFC 9728 Protected Resource Metadata; 401 `WWW-Authenticate: Bearer resource_metadata=..., scope=...`; validate token audience (RFC 8707 `resource`); never accept/passthrough other tokens; no tokens in query string; 403 `insufficient_scope` step-up with all needed scopes in one challenge; RFC 9207 `iss` validation; Client ID Metadata Documents preferred, DCR deprecated; stdio servers take creds from env, not OAuth.
- Tool contract: `inputSchema` default JSON Schema 2020-12; no-arg tools `{type:object, additionalProperties:false}`; `outputSchema` + `structuredContent` (also mirror as text); protocol errors (-32602 unknown tool) vs tool-execution errors (`isError:true`, actionable text); annotations are untrusted by clients; tool names 1-128 chars [A-Za-z0-9_.-]; don't mark secrets `x-mcp-header`.
- Security MUSTs: validate inputs, access control, rate limit, sanitize outputs.
- Tooling: MCP Inspector, conformance tests NEEDS_RESEARCH (name/URL not verified).
**Concrete additions.**
- SKILL.md: replace transport row with a "Which transport" rule (stdio for local single-user; Streamable HTTP for remote/multi-user; HTTP+SSE only for legacy clients and marked Deprecated); add "Spec pin" block: "Targets 2026-07-28; check https://modelcontextprotocol.io/specification/versioning before use; support 2025-11-25 clients only if required". Add 8-step "Build a server" procedure (decide transport -> define tools with schemas -> error taxonomy -> sandbox -> auth -> rate/size limits -> conformance/inspector run -> observability with `traceparent` in `_meta`).
- references/mcp-spec-2026-07-28-delta.md: table "2025-11-25 behavior -> 2026-07-28 behavior -> migration action" (initialize, sessions, GET stream, Last-Event-ID, elicitation/sampling, tasks, ping, logging/setLevel, resource not found -32002 -> -32602, error-code ranges -32020..-32099 reserved).
- references/mcp-auth-resource-server.md: 401/403 templates, PRM JSON example, audience check code (jose `jwtVerify` with `audience`), step-up flow; checklist from S3.
- references/tool-design.md: naming, description rubric (what/when/inputs/side effects), idempotency & `destructive` annotations, pagination, response size caps, example good/bad definitions, errors the model can fix.
- templates/ minimal TS server (stdio + Streamable HTTP) and Python server; scripts/: extend hygiene checker with `MCP-SSE-ONLY-TRANSPORT`, `MCP-NO-ORIGIN-CHECK`, `MCP-TOKEN-IN-QUERY`, `MCP-SESSION-STATE` (module-level maps keyed by connection), `MCP-NO-OUTPUTSCHEMA`.
**Anti-patterns.**
- Client hangs / JSON parse error on stdio -> `console.log` to stdout -> stderr only.
- Bad Origin accepted, DNS-rebinding exfil from a web page -> no Origin check, bind 0.0.0.0 -> validate Origin (403), bind localhost.
- Confused deputy: token minted for another API accepted -> no audience validation -> verify `aud` equals canonical server URI; reject others.
- Tools "disappear" behind load balancer -> state kept per connection/session -> use explicit handles, shared store.
- Model retries forever on validation failure -> protocol error thrown instead of `isError:true` with fix hint -> return tool execution error with what/why/how-to-fix.
**Verification.** Run Inspector/conformance against server NEEDS_RESEARCH for exact command; `curl -i -X POST $URL -H 'Origin: https://evil.example' ...` expects 403; `curl` without token expects 401 + `WWW-Authenticate resource_metadata`; header-body mismatch test expects 400 + -32020; `server/discover` returns versions; `python3 skills/mcp-engineering/scripts/verify_mcp_hygiene.py --strict`; path-traversal tests (`../`, symlink, absolute, `%2e%2e`).
Should trigger: (1) "Build an MCP server exposing our Postgres to Claude over HTTP with OAuth." (2) "My MCP tool returns errors the model can't recover from." Near-miss: "Call the Anthropic API with tool use in my app" (-> claude-api/ai skills).
**Sources.** S1 MCP Versioning (current=2026-07-28); S2 MCP changelog 2026-07-28; S3 MCP Authorization 2026-07-28; S4 MCP Streamable HTTP 2026-07-28; S16 MCP Tools 2026-07-28 (all fetched 2026-12-11, https://modelcontextprotocol.io/specification/2026-07-28/...).
**Priority: H.** Skill is materially stale versus a revision that removed its core mental model; highest impact in the category.

---------------------------------------------------------------------
## 4. local-first-data  (52 lines; ref: storage-and-public-private-boundaries (40 lines); script verify_local_first_hygiene)
**Current state.** Storage matrix (localStorage/IndexedDB/OPFS/SQLite WAL) + public/private vendoring + PARTIAL/NEEDS_RESEARCH markers. No sync, no conflict model, no eviction/durability handling beyond QuotaExceededError.
**Flags.** Matrix "SQLite (WAL)" row conflates desktop SQLite with browser; sqlite-wasm needs the VFS choice (opfs vs opfs-sahpool vs kvvfs). localStorage "<100 KB" guideline is unsourced (spec limit is ~5 MiB per origin) -> reword as a recommendation. [S11][S14]
**Gaps.**
- Durability: best-effort vs persistent; call `navigator.storage.persist()`, show `estimate()`; whole-origin eviction (all stores go together); Safari deletes script-written data after 7 days without interaction when ITP applies -> product must treat local data as a cache of sync'd truth unless exported. [S14]
- SQLite on the web: pick VFS (opfs-sahpool: fast, no COOP/COEP, single-tab by default; opfs: multi-tab, needs COOP/COEP and Worker; opfs-wl 3.53+), keep transactions short, handle SQLITE_BUSY, db can vanish; sahpool wipes on init failure by default. [S11]
- SQLite native: WAL same-host only (no NFS), checkpoint starvation, `wal_autocheckpoint`, `journal_size_limit`, SQLITE_BUSY handling, and WAL-reset bug in 3.7.0-3.51.2 -> require >= 3.51.3 (or 3.50.7/3.44.6 backports). [S10]
- No sync/conflict section: choose LWW (with HLC timestamps), per-field merge, CRDT (Yjs/Automerge) or server-authoritative op log; tombstones; schema-versioned sync protocol. NEEDS_RESEARCH on current library versions and maintained status.
- Multi-tab coordination: Web Locks API / BroadcastChannel leader election; SharedWorker availability on Android Chrome.
- Encryption at rest and key handling (WebCrypto non-extractable keys); export/import format with `schemaVersion` + checksum (exists but no example).
- Migration testing: forward-only versioned migrations with fixture databases from every released version.
**Concrete additions.**
- SKILL.md: decision flow "payload -> store" with thresholds as measured criteria; "Durability contract" 6-point checklist (persist() asked at moment of value, estimate() surfaced, export path, eviction-detect on boot, migration version, backup before migrate); worked example (offline notes app: IDB for records, OPFS+sahpool SQLite for search index, export zip).
- references/browser-storage-durability.md (from S14 + S11), references/sqlite-native-wal-ops.md (pragmas set: `journal_mode=WAL; synchronous=NORMAL; busy_timeout=5000; foreign_keys=ON; wal_autocheckpoint; journal_size_limit`, checkpoint cron, version gate >=3.51.3; litestream-style replication NEEDS_RESEARCH), references/sync-and-conflicts.md (decision table + op-log schema + HLC code), references/public-private-boundary-ci.md (existing rule turned into ESLint `no-restricted-imports` + CI grep).
- scripts/: add `check_sqlite_version.py` (fail if `sqlite3.sqlite_version_info < (3,51,3)` and not a patched backport), eviction smoke test page, boundary linter rule for `src/data/generated` imports.
**Anti-patterns.**
- Users report "my data vanished" on iOS Safari after a week -> ITP 7-day deletion on best-effort storage -> persist(), export prompt, server copy.
- `QuotaExceededError` on large import -> no estimate() preflight -> check headroom, stream import in chunks.
- `database is locked` across tabs with sahpool -> single-connection VFS shared by tabs -> leader tab via Web Locks, or use opfs VFS with COOP/COEP.
- Corrupt DB under concurrent writers on old SQLite -> WAL-reset bug -> upgrade >= 3.51.3.
- Lost edits after reconnect -> LWW with client wall clocks -> HLC or CRDT.
**Verification.** `PRAGMA journal_mode;` returns `wal`; `PRAGMA integrity_check;` ok; `SELECT sqlite_version();` >= 3.51.3; Playwright test that clears site data then asserts restore-from-export; `await navigator.storage.persisted()` logged; `python3 skills/local-first-data/scripts/verify_local_first_hygiene.py --strict`.
Should trigger: (1) "Make my notes app work offline and sync later." (2) "Where should I store 500 MB of user audio in the browser?" Near-miss: "Design a Postgres schema for orders" (-> database).
**Sources.** S10 sqlite.org/wal.html; S11 sqlite.org/wasm/doc/trunk/persistence.md; S14 MDN Storage quotas and eviction criteria (all fetched 2026-12-11). CRDT/HLC claims NEEDS_RESEARCH.
**Priority: H.** Short skill with the highest density of recent changes (SQLite bug, sahpool/opfs-wl) and a missing sync section.

---------------------------------------------------------------------
## 5. backend  (152 lines; 5 refs, templates, script)
**Current state.** Clean-architecture + RFC 7807 + idempotency (Redis) + OCC + graceful shutdown. Largest SKILL.md of the category; carries a copy of status-code table and Problem Details already duplicated in api-design.
**Flags (outdated/inaccurate).**
- "RFC 7807" throughout (SKILL.md, resilience ref, error catalog) -> superseded by RFC 9457. [S5]
- Idempotency: `PENDING -> 409` fine per draft; but the key format "UUIDv4 header" should be Structured Field String (quoted) per draft -09, still a draft. [S6]
- Graceful shutdown snippet: `server.close()` does not close idle keep-alive connections, no readiness flip, `process.exit` inside callback. Add readiness failing first, `closeIdleConnections()` (Node >=18.2 NEEDS_RESEARCH to confirm in Node docs), `Promise.race` on deadline. `console.info` in a backend conflicts with structured-logging rule.
- Status mapping lists 422 as "Unprocessable Entity" (RFC 9110 now "Unprocessable Content", 15.5.21). [S17]
**Gaps.** Duplication with api-design (single source of truth needed); no outbox/transactional messaging, no timeouts-budget propagation (deadline), no authN/authZ decision rules in SKILL.md (BOLA/IDOR tenant scoping lives in ref), no queue/worker/job patterns, no observability pointers, no data-layer rules for background jobs (SKIP LOCKED), no rate-limit header spec, no SSRF/outbound allow-list procedure, no Zod 4/Pydantic 2 version note (NEEDS_RESEARCH). Python/Node only; no Go/Java ecosystems (acceptable but state scope).
**Concrete additions.**
- SKILL.md: slim to ~100 lines by deleting duplicated Problem-Details/status tables and linking to api-design; add "Request lifecycle checklist" (authN -> authZ with tenant scope -> validate -> idempotency -> txn -> outbox -> response) and a "Which pattern" table (sync REST / queue worker / outbox / saga / cron) with thresholds (>2 s work or external side effect with retry -> queue).
- references/jobs-outbox-and-queues.md: Postgres outbox table DDL; worker `SELECT ... FOR UPDATE SKIP LOCKED` loop; retry with backoff+jitter and DLQ; idempotent consumer table; poison-message handling. (SKIP LOCKED: PostgreSQL docs SELECT FOR UPDATE, NEEDS_RESEARCH fetch.)
- references/shutdown-and-health.md: liveness vs readiness vs startup, shutdown sequence timings aligned to k8s `terminationGracePeriodSeconds` (default 30 s) NEEDS_RESEARCH, corrected handler.
- references/outbound-calls.md: per-hop timeouts (3 s connect/15 s read already house rule), retry only idempotent verbs, circuit breaker states, SSRF post-DNS validation procedure with test vectors (169.254.169.254, [::1], decimal IPs, DNS rebind).
- templates/: idempotency middleware (Postgres table `idempotency_keys(tenant_id,key,request_hash,status,response,locked_at,expires_at)` with unique `(tenant_id,key)`), RFC 9457 error handler, readiness endpoint.
- scripts/verify_api_contracts.py: add checks for `catch {}`, missing `Retry-After` on 429, `process.exit` in shutdown, `console.log` in handlers.
**Anti-patterns.**
- Pods killed with 502s on deploy -> server.close waits on keep-alives / readiness not flipped -> fail readiness, drain, close idle, hard deadline.
- Duplicate charges on retry -> idempotency check outside the transaction -> insert key row in same txn as side-effect record or use lock + request hash.
- Lost updates under concurrency -> read-modify-write without version -> OCC `WHERE version=:v`, rows-affected check (already in file; add test).
- Stack trace in 500 body -> default error handler -> central RFC 9457 handler with correlation ID.
- Unbounded fan-out OOM -> `Promise.all` over 10k items -> bounded concurrency (p-limit) + backpressure.
**Verification.** `kill -TERM <pid>` while `hey -z 30s` load: zero non-2xx other than 503 on readiness; integration test replaying same Idempotency-Key twice (same body -> identical response, one side effect; different body -> 422); `curl -s -o /dev/null -w '%{http_code}'` for 401/403/404/429(+Retry-After); `python3 skills/backend/scripts/verify_api_contracts.py --path src/`.
Should trigger: (1) "Add a payment endpoint that must not double-charge on retries." (2) "Our API drops requests during deployments." Near-miss: "Write an OpenAPI 3.2 spec for this resource" (-> api-design).
**Sources.** S5 RFC 9457; S6 Idempotency-Key draft-09; S17 RFC 9110 TOC (422 name, 409). Node/k8s/Postgres SKIP LOCKED items NEEDS_RESEARCH.
**Priority: M.** Content is mostly right; fix RFC refs, dedupe, add jobs/outbox and shutdown correctness.

---------------------------------------------------------------------
## 6. fullstack  (139 lines; refs: anti-mock-persistence-patterns, vertical-slice-architecture; script verify_end_to_end_integration)
**Current state.** Good anti-mock mandate and a task vertical-slice. Code smells in the template: `catch (err)` swallows the error without logging (violates own rule 'zero silent swallowing'); POST returns 500 body without `type`/correlation id; uses `validated.error.errors` (Zod 4 renamed to `.issues`; `.errors` removed - NEEDS_RESEARCH confirm in Zod 4 docs); `BOOLEAN DEFAULT 0` and `TIMESTAMP DEFAULT CURRENT_TIMESTAMP` in SQLite are loosely typed; no migrations runner; `id` supplied by client (fine for idempotent create but needs rationale); `created_at` in returned object is `new Date()` not DB value; no update/delete/list pagination; no test shown despite rule 4; no auth/tenant scope; no frontend half (only backend tiers shown).
**Gaps.** Missing: migrations tooling decision (drizzle-kit/prisma/atlas/sqlx/alembic) with one default; seed vs fixture data policy (allowed realistic seed from files vs prohibited mocks); test DB strategy (real SQLite in-memory/Testcontainers Postgres) - "in-memory SQLite" is allowed in ref but must not mask PG-specific behavior; contract test between FE and BE (shared schema package / OpenAPI-generated client); optimistic UI rollback example; env/config; Definition of Done.
**Concrete additions.**
- SKILL.md: add "Slice Definition of Done" (schema+migration, repo, service, route with validation + RFC 9457 errors, client hook with loading/error/optimistic rollback, integration test, seed, docs) and "Stack default decision table" (SQLite/better-sqlite3 for local/single-node; Postgres for multi-user; when to switch). Fix template to be spec-compliant (log+rethrow to error handler; use `.issues`; STRICT table in SQLite NEEDS_RESEARCH confirm `STRICT` keyword version >=3.37; RETURNING clause to read DB-generated values).
- references/slice-test-recipes.md: supertest/Hono `app.request` integration test hitting real DB; Playwright accessible-locator E2E; contract test generating TS client from OpenAPI.
- references/mock-vs-fixture-policy.md: table of what is allowed (test doubles at third-party HTTP boundary via MSW; deterministic seed files in repo) vs prohibited (arrays standing in for tables in prod paths).
- templates/: full working slice (migration, repo, route, React/TanStack Query hook with `onMutate/onError` rollback, test).
- scripts/verify_end_to_end_integration.py: flag `.errors` usage? no; add `SLICE-NO-TEST` (route file without sibling test), `SLICE-CATCH-SWALLOW`.
**Anti-patterns.**
- UI shows saved item that is gone after refresh -> optimistic update without server confirm/rollback -> `onError` restore + invalidate.
- Works on SQLite, breaks on Postgres (case/collation, boolean, timestamptz) -> dev/prod DB mismatch -> run integration suite on prod engine (Testcontainers).
- Route 500s with no trace -> swallowed catch -> rethrow to central handler logging correlation ID.
- `mockUsers` re-introduced "temporarily" -> no CI gate -> verify script in CI with `--strict`.
**Verification.** `curl -X POST /tasks` then restart server then `GET /tasks` shows row (persistence proof); `python3 skills/fullstack/scripts/verify_end_to_end_integration.py --path .`; test suite includes at least one round-trip test per mutation route; Playwright `getByRole` test of optimistic rollback with `route.abort()`.
Should trigger: (1) "Add a comments feature end to end: table, API, UI." (2) "Replace the hard-coded users array with real storage." Near-miss: "Tune slow Postgres query" (-> database).
**Sources.** Zod 4 `.issues`: NEEDS_RESEARCH (zod.dev not fetched). SQLite STRICT tables: NEEDS_RESEARCH. Others repo-internal.
**Priority: M.** Template bugs undermine the skill's own rules; moderate effort.

---------------------------------------------------------------------
## 7. api-design  (117 lines; refs: idempotency-and-versioning, rfc-7807-problem-details; script validate_openapi_spec)
**Current state.** Names OpenAPI 3.1 and RFC 7807 as the standard. Deprecation section is correct and current (`Deprecation: @<unix>` matches RFC 9745 structured date; Sunset HTTP-date). [S18] Example timestamps/dates self-consistent (Sunset 11 Nov 2026 is already past as of 2026-12-11; refresh example). Ref filename `rfc-7807-problem-details.md` is stale.
**Flags.** (a) RFC 7807 -> RFC 9457 (July 2023): `application/problem+json` unchanged; adds HTTP Problem Types registry, guidance on multiple problems (return most relevant; same-type -> extension array e.g. `errors`), non-dereferenceable type URIs. [S5] (b) OpenAPI 3.2.1 is latest (2026-09-10); skill pins 3.1 with no upgrade guidance. [S7] (c) Idempotency-Key described as UUIDv4 raw string; draft-09 says Structured Field String, 409/422/400 semantics (matches file), still Internet-Draft; add expiry-policy doc requirement. [S6] (d) 422 renamed "Unprocessable Content". [S17] (e) 400 vs 422 split in file is a defensible house rule but note draft/RFC usage; `timestamp` field in example is non-standard extension (fine, label as extension).
**Gaps.**
- Version choice rule: 3.1 vs 3.2 (tooling support NEEDS_RESEARCH per linter/codegen); 3.2 features worth using: `query` method (RFC 10008, safe+idempotent with body) for complex search instead of POST-as-search; `additionalOperations`; SSE/streaming media types for event streams; `$self`.
- Missing: conditional requests/ETag + `If-Match` (OCC at HTTP level, 412/428), PATCH semantics (RFC 7396 merge patch vs RFC 6902), `Prefer`, `Retry-After` with 429/503, RateLimit headers (IETF draft; NEEDS_RESEARCH status), pagination links (RFC 8288 `Link`), `Location` on 201/202 async pattern, long-running operations (202 + status resource), bulk operations, partial responses, field naming/casing and time (RFC 3339) conventions, ID format (uuidv7 vs ULID), multi-tenant/BOLA considerations, webhooks (signature, retry, replay protection), breaking-change taxonomy and compat checking (oasdiff NEEDS_RESEARCH), contract testing (Schemathesis/Dredd NEEDS_RESEARCH), security schemes (OAuth2/OIDC/mTLS in `components.securitySchemes`), error-type registry doc page.
- No design-review checklist or breaking-change decision rule; no worked end-to-end example (spec fragment for one resource).
**Concrete additions.**
- SKILL.md: rename section to RFC 9457; add "Design procedure" (resources -> operations -> schemas -> errors -> auth -> pagination/filters -> idempotency/concurrency -> versioning/deprecation -> examples -> lint -> contract tests); "Breaking vs non-breaking" table (remove field, narrow type, new required request field, enum add (breaking for clients that exhaustively switch), default change); "Choose status code" decision list.
- references/problem-details-rfc9457.md (rename from 7807 file): envelope, `type` URI policy (stable, documented, non-dereferenceable allowed), multi-error pattern (`errors[]` extension on a validation type), `instance`, never leak internals, `Content-Language`, example per status; migration note "7807 clients remain compatible".
- references/idempotency-and-versioning.md: update to SF-String syntax, expiry docs, fingerprint rules, status-code table with draft cite, DB schema.
- references/openapi-3-2-authoring.md: skeleton spec (securitySchemes, reusable `components.responses.Problem`, pagination params, `Idempotency-Key` header param, examples), 3.1->3.2 migration, linting (Spectral/Redocly NEEDS_RESEARCH versions), `oasdiff breaking` in CI.
- references/http-semantics-cheatsheet.md: ETag/If-Match, PATCH, 202 async, QUERY.
- scripts/validate_openapi_spec.py: accept `openapi: 3.1.x|3.2.x`; rules for `application/problem+json` on 4xx/5xx, `Retry-After` on 429, `Location` on 201, `Idempotency-Key` on unsafe POST, `security` present, `operationId` unique, examples present.
**Anti-patterns.**
- Clients break after "additive" change -> new enum value / new required field -> additive-only rule + compat check in CI.
- Same key accepted with different body -> only key stored, no request fingerprint -> store hash, return 422.
- Offset pagination duplicates/misses rows -> unstable ordering -> keyset cursor on `(sort_col,id)` (already in file; add test).
- Validation endpoint returns 20 separate problems as 20 responses/or only first -> misuse of multiple-problem guidance -> single `validation-error` type with `errors[]`.
- Deprecation headers ignored by clients -> sent only in docs -> emit `Deprecation`, `Sunset`, `Link rel=deprecation` on every response and log caller usage.
**Verification.** `npx @stoplight/spectral-cli lint openapi.yaml` or Redocly lint NEEDS_RESEARCH exact CLI; `oasdiff breaking base.yaml head.yaml` exit code; Schemathesis run against staging; `curl -i` shows `Content-Type: application/problem+json`; replay test for Idempotency-Key (same body identical bytes; different body 422); `python3 skills/api-design/scripts/validate_openapi_spec.py spec.yaml`.
Should trigger: (1) "Design the REST API and OpenAPI spec for a booking service." (2) "How should my API return validation errors and handle retries?" Near-miss: "Implement the Express handler for POST /bookings" (-> backend/fullstack).
**Sources.** S5 RFC 9457; S6 Idempotency draft-09; S7 OpenAPI 3.2.1; S17 RFC 9110; S18 RFC 9745 Deprecation header (fetched 2026-12-11). RFC 8594 Sunset: referenced via S18. ETag/PATCH/RateLimit items NEEDS_RESEARCH.
**Priority: H.** Standard names are outdated and the skill is the contract source of truth for backend/fullstack; low effort (rename + 3 refs).

---------------------------------------------------------------------
## 8. database  (129 lines; refs: 6; templates: migration_expand_contract.sql, drizzle_schema_template.ts; scripts: verify_database_hygiene, manage_deduplicated_backup)
**Current state.** Strongest-structured skill: expand/contract diagram, CONCURRENTLY, lock_timeout, pool sizing formula, N+1, backups. Mentions "PG 11+ instant defaults" (now ancient; PG 14 EOL, min supported 15). `statement_timeout='15s'` for DDL is wrong for backfills/index builds (CONCURRENTLY can exceed it) - scope it. Pool formula presented as law (`cores*2+spindles`) - mark as starting point and bound by `max_connections`/PgBouncer.
**Gaps vs current PostgreSQL (docs for 19/18, S8/S9/S19).**
- Version baseline: target PG 15-19; PG 18 features usable in new designs: `uuidv7()` (time-sortable PKs, better index locality than random v4), virtual generated columns default, AIO, skip scan on multicolumn btree (changes "equality column first" advice: leading column omission can now be served), `pg_upgrade` keeps planner stats (extended stats not preserved), OAuth auth. [S9]
- Lock matrix missing. Documented: default ALTER TABLE = ACCESS EXCLUSIVE; `VALIDATE CONSTRAINT` = SHARE UPDATE EXCLUSIVE; `ADD FOREIGN KEY` = SHARE ROW EXCLUSIVE on both tables; non-volatile `ADD COLUMN DEFAULT` is metadata-only; volatile default, stored generated, identity, constrained domains rewrite. [S19]
- Safe NOT NULL procedure: `ADD CONSTRAINT ... CHECK (col IS NOT NULL) NOT VALID` -> `VALIDATE CONSTRAINT` -> `SET NOT NULL` (scan skipped) -> drop check; PG18+ can use `NOT NULL ... NOT VALID` directly. [S19][S9]
- FK add: `NOT VALID` then `VALIDATE`. Index: `CREATE INDEX CONCURRENTLY` (cannot run in a txn block; leaves INVALID index on failure -> check `pg_index.indisvalid`, drop and retry) NEEDS_RESEARCH cite CREATE INDEX docs. `DETACH PARTITION CONCURRENTLY` (not with default partition). [S19]
- Lock-queue hazard: DDL waiting for ACCESS EXCLUSIVE blocks all later queries; lock_timeout + retry loop is the mitigation (file has lock_timeout but no retry procedure).
- Backfill procedure: keyset batches, commit per batch, throttle on replication lag, idempotent, resumable checkpoint, verification query (counts/checksums), then flip reads. Diagram says 5,000 rows; give rule: size so each batch < ~100 ms-1 s NEEDS_RESEARCH.
- Rename column/table zero-downtime (never RENAME in one step; view/dual-write), enum add value, type change via new column.
- Missing: SQLite migration reality (ALTER limited; table-rebuild 12-step procedure; `PRAGMA foreign_keys`, `user_version`), RLS/tenant indexes, isolation levels & serialization-failure retry, `pg_stat_statements`, `EXPLAIN (ANALYZE, BUFFERS)` interpretation rubric, autovacuum/bloat, partitioning rules, backup/restore verification (PITR, restore drill), logical replication for major upgrades, managed-DB caveats (Cloud SQL/RDS/Supabase).
- Deletion gate is good; add a "reversible deletion" ladder (soft-delete -> rename-aside -> archive -> drop after N days).
**Concrete additions.**
- SKILL.md: add "Migration risk classifier" table: operation -> lock -> safe pattern (ADD COLUMN, ADD COLUMN DEFAULT volatile, SET NOT NULL, ADD FK, ADD CHECK, CREATE INDEX, DROP INDEX CONCURRENTLY, ALTER TYPE, RENAME, DROP COLUMN, ADD ENUM VALUE, ATTACH/DETACH PARTITION); "Run order" 8 steps (backup gate -> lock_timeout/retry -> expand -> deploy dual-write -> backfill -> verify -> contract after N releases -> post-check); PG version gate sentence.
- references/zero-downtime-migrations.md: expand with the classifier, worked example "split `users.name` into first/last" and "add NOT NULL to 500M-row table" with exact SQL and rollback per step; retry-wrapper snippet (`SET lock_timeout='2s'` loop with jitter) in SQL/psql and app code.
- references/sqlite-migrations.md: table-rebuild procedure, `PRAGMA user_version`, WAL pragmas, version gate >= 3.51.3 [S10].
- references/pg18-19-feature-notes.md: uuidv7 decision rule (public IDs vs internal), skip scan impact on index design, virtual generated columns (can't be indexed? NEEDS_RESEARCH), AIO config (`io_method`).
- references/restore-drills.md: PITR + monthly restore test checklist; verify backup by restoring to scratch and running row-count/checksum.
- scripts/verify_database_hygiene.py: add rules `MIG-ADD-NOTNULL-DIRECT`, `MIG-INDEX-NOT-CONCURRENT` (exists), `MIG-FK-NOT-VALID-MISSING`, `MIG-RENAME-DIRECT`, `MIG-NO-LOCK-TIMEOUT`, `MIG-CONCURRENTLY-IN-TXN`; add `--sql-only` fixture tests.
**Anti-patterns.**
- Site hangs for minutes during deploy; `pg_stat_activity` shows many `waiting` behind one ALTER -> DDL queued for ACCESS EXCLUSIVE behind a long txn -> `lock_timeout` + retry, kill long txns first.
- `ERROR: CREATE INDEX CONCURRENTLY cannot run inside a transaction block` -> migration tool wraps in txn -> disable txn for that migration.
- Invalid index left after failed concurrent build (`indisvalid=false`) -> aborted build -> DROP INDEX CONCURRENTLY, rebuild.
- `SET NOT NULL` takes minutes with writes blocked -> full scan under ACCESS EXCLUSIVE -> CHECK NOT VALID + VALIDATE first (or PG18 NOT NULL NOT VALID).
- `remaining connection slots are reserved` -> app pool x replicas > max_connections -> PgBouncer transaction pooling, size from total not per-pod.
**Verification.** In staging with prod-sized data: `psql -c "\timing" -f migration.sql` under concurrent `pgbench -T60` load, assert p99 latency spike < threshold; `SELECT * FROM pg_locks WHERE NOT granted;` empty during migration; `SELECT indexrelid::regclass FROM pg_index WHERE NOT indisvalid;` empty after; `SELECT convalidated FROM pg_constraint WHERE conname=...` true; row parity query between old/new columns = 0 diffs; `python3 skills/database/scripts/verify_database_hygiene.py --strict`; backup manifest SHA recorded before destructive step.
Should trigger: (1) "Add a NOT NULL column with a foreign key to our 300M-row orders table without downtime." (2) "Our Postgres hits max_connections after we scaled pods." Near-miss: "Design a Firestore data model" (-> firebase).
**Sources.** S8 PostgreSQL versioning policy (2026-12); S9 PostgreSQL 18 release notes; S19 PostgreSQL docs ALTER TABLE (current = 19) (all fetched 2026-12-11); S10 SQLite WAL. CREATE INDEX CONCURRENTLY invalid-index behavior, SKIP LOCKED, pgbench: NEEDS_RESEARCH fetch.
**Priority: H.** Most-used skill in category; precise lock matrix and NOT NULL/FK recipes are high-value and well-sourced.

---------------------------------------------------------------------
## 9. data-pipelines  (118 lines; refs: duckdb-and-dlq-patterns, streaming-etl-and-arrow; script verify_pipeline_integrity)
**Current state.** Five gates (chunked IO, validation, DLQ, DuckDB/Arrow, idempotent sink). Example validates row-by-row with Pydantic (slow) and `amount: float` for money (precision defect; use Decimal/integer minor units). DuckDB example opens `:memory:` (fine) but is written against a pre-2.0 world; no version or storage-format note. `str(err)` into DLQ loses structure (use `err.errors()`). DLQ batch has no cap or persistence shown.
**Flags (current state).** DuckDB 2.0.0 LTS (Oct 2026) changes default storage format (not readable by <2.0), adds quack client/server (`CONNECT`), stable C extension API; 1.5 supported to Mar 2027. Pin the version and document file-format compatibility; `ATTACH` of older files needs migration. [S12] Details of 2.0 SQL changes (VARIANT, NEAREST join, triggers) are from secondary coverage -> NEEDS_RESEARCH against duckdb.org release notes before the skill cites them.
**Gaps.**
- Engine choice rule: DuckDB vs Polars (lazy/streaming) vs Pandas vs Arrow compute vs Spark; thresholds (fits in RAM? single node? need SQL?).
- DuckDB operational knobs: `memory_limit`, `threads`, `temp_directory` + `max_temp_directory_size` for spill, `preserve_insertion_order=false` for large exports, `COPY ... TO ... (FORMAT parquet, COMPRESSION zstd, ROW_GROUP_SIZE ...)`, Hive partitioned writes, `read_csv` options (`ignore_errors`, `store_rejects` -> built-in reject tables; use as DLQ source) NEEDS_RESEARCH cite DuckDB docs; single-writer constraint on a database file; concurrent readers via read-only attach.
- Arrow: RecordBatch streaming via `pyarrow.ipc`/`RecordBatchReader`, zero-copy handoff DuckDB<->Arrow (`con.execute(...).fetch_record_batch()`), schema evolution, dictionary encoding, memory pool limits; ADBC for DB access NEEDS_RESEARCH.
- Idempotency mechanics: deterministic `batch_id = hash(source_uri, etag/mtime, schema_version)`, `MERGE`/`INSERT ... ON CONFLICT` or write-to-staging + atomic rename/swap, watermarks/checkpoint table, exactly-once = at-least-once + idempotent sink, late/out-of-order data, replay procedure.
- Data quality: contract tests (null rate, uniqueness, referential, freshness, distribution drift), quarantine thresholds (abort if DLQ rate > X%), DLQ lifecycle (owner, retention, replay tool), PII in DLQ.
- Orchestration/observability: run ledger table, metrics (rows in/out/dlq, lag, duration), OpenTelemetry spans.
- Missing: file-format guidance (Parquet vs CSV vs JSONL, schema inference dangers, encoding/BOM/timezones/decimal), incremental loads, backfills, testing with small golden datasets.
**Concrete additions.**
- SKILL.md: "Engine decision table" and "Idempotent run protocol" (7 steps: compute batch_id -> check ledger -> stage -> validate -> quarantine -> atomic publish -> ledger commit) and "Abort thresholds" rule (DLQ>1% default, configurable); fix examples (Decimal, `err.errors()`, vectorized validation via DuckDB/Arrow with `TRY_CAST` for bulk path; Pydantic only for small/complex rows).
- references/duckdb-operations.md: settings table, spill, concurrency model, 2.0 format/migration note, extension install policy (offline/air-gapped), worked example: 50 GB CSV -> validated Parquet with `store_rejects` DLQ and parity checks.
- references/idempotent-sinks-and-checkpoints.md: ledger DDL, merge patterns for Postgres/DuckDB/Parquet partitions (overwrite-partition semantics), replay runbook.
- references/data-quality-and-dlq-lifecycle.md: DLQ schema (run_id, source_offset, raw_bytes, error_code, error_path, first_seen, replayed_at), thresholds, replay CLI skeleton.
- scripts/verify_pipeline_integrity.py: add `PIPELINE-FLOAT-MONEY`, `PIPELINE-NO-RUN-LEDGER`, `PIPELINE-DUCKDB-NO-MEMORY-LIMIT`, `PIPELINE-STR-ERR-DLQ`; fixture tests.
**Anti-patterns.**
- OOM kill on `pd.read_csv` of 20 GB -> eager load -> DuckDB `read_csv` streaming / chunked reader / Polars lazy `scan_csv().sink_parquet()`.
- Duplicate rows after retry -> append-only sink with no batch key -> staging table + `MERGE`/replace-partition + ledger.
- Totals off by cents -> float money -> Decimal(18,4) or integer minor units end to end.
- Pipeline "succeeds" with 40% rows quarantined -> no abort threshold -> fail the run above threshold, alert.
- `IO Error: ... database file ... version` after upgrade -> DuckDB 2.0 format change -> pin version, export/import or migrate, per upgrade guide. [S12]
**Verification.** Run twice on same input: row count and checksum identical (`SELECT count(*), sum(hash(t)) FROM sink`); DLQ rows + sink rows == source rows; `/usr/bin/time -l` peak RSS under cap with `memory_limit` set; `duckdb --version`; `python3 skills/data-pipelines/scripts/verify_pipeline_integrity.py --strict`; golden-file test with deliberately poisoned rows asserting DLQ content.
Should trigger: (1) "Load 30 GB of messy CSVs into Parquet, quarantine bad rows, rerunnable." (2) "Aggregate S3 Parquet locally with DuckDB without blowing memory." Near-miss: "Build a Grafana dashboard for service latency" (-> observability).
**Sources.** S12 DuckDB 2.0.0 LTS announcement via web search results (https://duckdb.org/2026/10/21/announcing-duckdb-200, title "Announcing DuckDB 2.0.0 LTS 'Cinnamon Teal'", 2026-10-21; content seen only as a search summary, page itself not fetched; confirm before citing specifics). DuckDB settings/store_rejects, Polars, Arrow: NEEDS_RESEARCH.
**Priority: M.** Real correctness bugs in examples (float money, error strings) and a 2.0 compatibility trap; reference expansions are medium effort.

---------------------------------------------------------------------
## Cross-cutting observations
1. Stale standard names recur across 5+ skills: "RFC 7807" (backend, api-design, fullstack, worker.md, CLAUDE.md-level rules) -> RFC 9457. Do one repo-wide rename (keep "7807 compatible" note); the references filename `rfc-7807-problem-details.md` should be renamed with a redirect line. Also "422 Unprocessable Entity" -> "Unprocessable Content".
2. One source of truth: status codes, Problem Details, idempotency are duplicated in backend and api-design. Make api-design canonical; backend links. Saves ~60 lines of SKILL.md tokens.
3. Add a "Spec pin & freshness" header line to each standards-bound skill (e.g. "Targets MCP 2026-07-28, OpenAPI 3.2.1, PG 15-19, SQLite >= 3.51.3, DuckDB 2.0 LTS, FFmpeg 8.x/9.x; verified 2026-12-11") plus a re-verify URL. Standards in this category changed in the last 5 months (MCP 2026-07-28, OpenAPI 3.2.1, PG19, DuckDB 2.0, FFmpeg 9.1).
4. Pattern for new content: per skill add (a) decision table, (b) numbered procedure, (c) anti-pattern table in signature -> cause -> fix form, (d) verification commands. Keep these in SKILL.md only as short tables (~30 lines added) and push worked examples/long recipes to references/; add test fixtures under tests/ for any new script rule.
5. Examples violate the repo's own rules (swallowed catch in fullstack template, `console.info` in backend shutdown, float money, bracket drawing bug). Add a CI step running each skill's code blocks through lint/type-check or at least the repo's own verify scripts.
6. Verification scripts are regex auditors; add fixture-driven tests per rule (one pass and one fail sample) so rules don't silently rot, and have them print rule IDs referenced by the anti-pattern tables.
7. Skill descriptions: add trigger phrases and negative scope ("not for ...") to the descriptions of mcp-engineering, api-design, database, backend/fullstack to reduce routing overlap; the near-misses above show the overlap pairs (api-design vs backend, database vs fullstack, video-editing vs browser-media-wasm).
8. Items left NEEDS_RESEARCH (not fetched): Zod 4 API specifics, SQLite STRICT/versions, Node closeIdleConnections, k8s grace period, FFmpeg filter docs and loudness targets, COOP/COEP/credentialless details, CRDT library status, Spectral/oasdiff/Schemathesis CLIs, DuckDB 2.0 release-note specifics, CREATE INDEX CONCURRENTLY failure semantics, RateLimit header draft status, MCP conformance tooling.

## Sources
- S1 Model Context Protocol, "Versioning" (current = 2026-07-28), fetched 2026-12-11: https://modelcontextprotocol.io/specification/versioning
- S2 MCP, "Key Changes" (changelog 2025-11-25 -> 2026-07-28), fetched 2026-12-11: https://modelcontextprotocol.io/specification/2026-07-28/changelog
- S3 MCP, "Authorization" 2026-07-28, fetched 2026-12-11: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
- S4 MCP, "Streamable HTTP" 2026-07-28, fetched 2026-12-11: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
- S16 MCP, "Tools" 2026-07-28, fetched 2026-12-11: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
- S5 RFC 9457 Problem Details for HTTP APIs, July 2023, obsoletes RFC 7807: https://www.rfc-editor.org/rfc/rfc9457.html
- S6 IETF draft-ietf-httpapi-idempotency-key-header-09 (2026-11-21): https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/
- S7 OpenAPI Specification v3.2.1 (2026-09-10): https://spec.openapis.org/oas/latest.html
- S17 RFC 9110 HTTP Semantics (422 Unprocessable Content s15.5.21; 409 s15.5.10; TOC only read): https://www.rfc-editor.org/rfc/rfc9110.html
- S18 RFC 9745 The Deprecation HTTP Response Header Field: https://www.rfc-editor.org/rfc/rfc9745.html
- S8 PostgreSQL Versioning Policy (page state Dec 2026): https://www.postgresql.org/support/versioning/
- S9 PostgreSQL 18 Release Notes: https://www.postgresql.org/docs/18/release-18.html
- S19 PostgreSQL ALTER TABLE (docs "current" = 19): https://www.postgresql.org/docs/current/sql-altertable.html
- S10 SQLite, "Write-Ahead Logging": https://www.sqlite.org/wal.html
- S11 SQLite Wasm, "Persistence": https://sqlite.org/wasm/doc/trunk/persistence.md
- S12 DuckDB, "Announcing DuckDB 2.0.0 LTS 'Cinnamon Teal'" 2026-10-21 (web-search summary only): https://duckdb.org/2026/10/21/announcing-duckdb-200 ; docs https://duckdb.org/docs/2.0/
- S13 FFmpeg download/releases page (9.1 2026-11-20): https://ffmpeg.org/download.html
- S14 MDN, "Storage quotas and eviction criteria": https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria
- S15 MDN, "WebCodecs API": https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API
