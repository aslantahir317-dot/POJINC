# POJINC — Large-Scale AI Ecosystem Research

Date: 2026-12-17
Branch: pojinc-os-independent

## Scope and honesty

This report is a desk-research synthesis of public AI model catalogs, leaderboards, provider documentation, and operating-system engineering references. It is **not** a record of 1,000 direct interviews or 1,000 separate model conversations. Public directories list thousands of models, but listing a model does not mean its chat endpoint is publicly accessible or that it was individually queried.

Public catalog snapshots consulted:
- llmmodels.org reports 3,266 language and multimodal models from 333 organizations (snapshot described as Dec 10, 2026).
- AIMap reports 1,111 models and 3,169 scores across 23 benchmarks.
- models.fru.dev reports 1,138 ranked models across 28 leaderboards.
- OpenRouter publishes usage-based model rankings and task categories.

These counts are catalog/leaderboard counts, not 1,000 independent opinions.

## Research sources

- https://llmmodels.org/
- https://aimap.page/en/benchmarks/
- https://models.fru.dev/
- https://openrouter.ai/rankings/
- https://openrouter.ai/rankings?models=open
- https://docs.kernel.org/mm/
- https://github.com/limine-bootloader/limine
- https://github.com/SerenityOS/serenity
- https://github.com/QwenLM/Qwen3
- https://api-docs.deepseek.com/guides/tool_calls/
- https://developers.openai.com/api/docs/models
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://ai.google.dev/gemini-api/docs/models

## Main findings

The public ecosystem spans general reasoning, coding, tool use, vision, speech, retrieval, and small/open-weight models. Model rankings differ by benchmark and workload; no single ranking establishes a universally best model. For POJINC, the important lesson is to select models by measured task performance, latency, memory footprint, licensing, privacy, and availability.

## 100 synthesized engineering ideas for POJINC

These are original engineering proposals synthesized from common capabilities and practices in the ecosystem. They are not attributed as direct quotes or recommendations from individual models.

### Kernel, memory, and reliability
1. Keep a known-good boot image for every release.
2. Add deterministic PMM tests.
3. Detect invalid frees and allocator corruption.
4. Track heap allocation sizes in debug builds.
5. Add guard regions around debug allocations.
6. Add virtual memory and page-table validation.
7. Separate kernel and user address spaces.
8. Add exception diagnostics with register dumps.
9. Add a monotonic timer.
10. Add a preemptive scheduler.
11. Add kernel stack protection.
12. Add a kernel panic screen and serial log.
13. Add a watchdog for stalled tasks.
14. Add boot-stage timing measurements.
15. Add a memory map viewer.
16. Add resource quotas for processes.
17. Add a low-memory recovery path.
18. Add kernel configuration profiles.
19. Add architecture-specific code behind interfaces.
20. Add QEMU regression tests to every kernel change.

### Files, processes, and applications
21. Design a VFS before adding multiple filesystems.
22. Start with an initramfs or RAM filesystem.
23. Add block-device abstraction.
24. Add persistent filesystem support only after storage drivers.
25. Add file permissions and ownership.
26. Add process lifecycle APIs.
27. Add inter-process communication.
28. Add a documented executable format.
29. Add a user-space loader.
30. Add a package manifest format.
31. Verify package checksums.
32. Support signed update manifests.
33. Add atomic update and rollback.
34. Add application sandbox profiles.
35. Add per-app storage directories.
36. Add process and service supervision.
37. Add crash reports.
38. Add a recovery environment.
39. Add a minimal system service manager.
40. Add a reproducible build manifest.

### Desktop, input, and accessibility
41. Bring up framebuffer output before a full graphics stack.
42. Add a text console independent of the desktop.
43. Add keyboard input with layout mapping.
44. Add mouse input abstraction.
45. Add a basic window manager.
46. Add a compositing strategy only when hardware supports it.
47. Add a file manager over VFS APIs.
48. Add a settings application.
49. Add accessibility hooks from the beginning.
50. Add localization catalogs.
51. Add a notification service.
52. Add clipboard service with app permissions.
53. Add screenshot capture with user-visible controls.
54. Add display mode detection.
55. Add input-device diagnostics.

### Networking and security
56. Keep networking in user-space services where practical.
57. Define a network-device interface.
58. Add loopback networking for tests.
59. Add IPv4 support and later IPv6.
60. Add DNS resolver with bounded caching.
61. Use maintained TLS implementations rather than custom cryptography.
62. Verify certificates and update metadata.
63. Add a firewall policy interface.
64. Add per-app network permissions.
65. Add secure secret storage.
66. Never store API keys in source control.
67. Redact secrets from logs.
68. Add signed system updates.
69. Add audit logs for privileged actions.
70. Require explicit approval for destructive operations.
71. Isolate untrusted applications.
72. Add a security update channel.
73. Add dependency and license scanning.
74. Add fuzz tests for parsers.
75. Add malformed-input tests for system APIs.

### AI core and model orchestration
76. Define a stable local NOVA.1 API.
77. Add model capability metadata.
78. Route coding tasks to models tested for coding.
79. Route vision tasks only to vision-capable models.
80. Prefer local inference for private/offline tasks.
81. Make online providers optional.
82. Add provider health checks.
83. Add timeouts and bounded retries.
84. Add fallback providers without silently changing privacy settings.
85. Track latency and memory per model.
86. Track token/context limits.
87. Add a model download integrity check.
88. Add model license metadata.
89. Add prompt and tool-call versioning.
90. Add structured output validation.
91. Add retrieval over user-approved local documents.
92. Make memory inspectable and editable by the user.
93. Separate short-term task context from long-term memory.
94. Add source citations to research answers.
95. Record uncertainty and distinguish facts from suggestions.

### AI agents, development, and quality
96. Let coding agents propose patches rather than directly editing protected system files.
97. Build generated code in a restricted workspace.
98. Run unit tests before proposing installation.
99. Compare generated patches against the current repository state.
100. Produce a build report with changed files, tests, warnings, and rollback instructions.

## Recommended model evaluation protocol

Do not select models by brand name or popularity alone. Create a POJINC benchmark suite:
- Turkish instruction following.
- C and Rust kernel-code review.
- Debugging from compiler and QEMU logs.
- Structured tool-call correctness.
- Long-context repository understanding.
- Vision-based UI inspection (when supported).
- Latency and peak RAM on the target device.
- Offline availability and license suitability.

For each candidate, record model/version, date, hardware, prompt set, pass rate, latency, peak memory, license, and whether the result was independently reproduced. Avoid publishing provider secrets or private prompts.

## Immediate POJINC action plan

1. Stabilize the current PMM and heap tests before adding new kernel features.
2. Add a repeatable CI report and preserve the last known-good ISO.
3. Implement virtual memory and exception diagnostics.
4. Add timer and scheduler.
5. Add user/kernel boundary and system calls.
6. Add VFS and a RAM filesystem.
7. Add keyboard and framebuffer console.
8. Add user-space services and app loader.
9. Integrate NOVA.1 through a separate, permission-scoped service.
10. Add model benchmarking only after the local AI endpoint is reliably available.

## Important limitations

- A model catalog is not proof that every model can be contacted.
- Leaderboard position is not a guarantee of suitability for embedded or kernel engineering.
- Large models may be impossible to run on low-RAM phones.
- AI-generated kernel code must be reviewed and tested; it must never be trusted solely because a model produced it.
- POJINC is an early OS project. Features are complete only after reproducible builds and acceptance tests pass.


## Capability-focused AI model audit (added 2026-12-17)

This section answers the practical question: what can models actually do? A catalog entry should be checked for each capability below; capabilities must not be assumed from a provider or model-family name.

### Capability fields to record for every model

| Field | What to inspect | Why POJINC cares |
|---|---|---|
| Text input/output | Chat, instruction following, multilingual output | Main assistant interface |
| Reasoning | Configurable reasoning/thinking modes, math and multi-step tasks | Planning and debugging |
| Coding | Code generation, repository editing, code review | Development agent |
| Tool/function calling | Typed function calls, parallel calls, tool routing | Controlled system actions |
| Web search/grounding | Search integration and citation/grounding support | Current research |
| Computer use | Screenshot understanding and UI actions | Optional desktop assistant |
| Vision input | Image and screenshot understanding | UI diagnostics |
| Audio input | Speech recognition and audio understanding | Voice interface |
| Audio output | Text-to-speech and speech generation | Spoken responses |
| Video input | Video/frame understanding | Tutorial and screen analysis |
| Image generation/editing | Create or modify images | Creative applications |
| Video generation/editing | Create or edit video | Optional media tools |
| Embeddings | Vector representations | Semantic file search |
| Structured output | JSON/schema-constrained output | Reliable automation |
| Long context | Context window and maximum output | Repository/document analysis |
| File input | PDF and other document formats | User document workflows |
| Fine-tuning | Whether custom training is supported | Specialized adaptation |
| Caching/batch | Prompt caching and batch processing | Cost/latency optimization |
| Open weights | Weight availability and license | Local/offline deployment |
| Runtime footprint | RAM, VRAM, disk, quantization, CPU/GPU support | Realistic device selection |
| Availability | API, region, rate limits, lifecycle | Deployment reliability |
| Data policy | Retention, training use, privacy controls | User data protection |

### Capability examples verified from current primary documentation

- **OpenAI model/tool ecosystem:** model catalog exposes task-specific model selection; tool documentation describes web search, file search, function calling, remote MCP, shell, and computer-use integrations. Tool availability depends on the model and API integration.
- **Google Gemini ecosystem:** official model documentation describes text/image/video/audio/PDF inputs across model families, coding and reasoning models, tool use, image/video/music generation, speech synthesis/transcription, and real-time audio/video interfaces. Individual features vary by model and product.
- **Anthropic Claude ecosystem:** current model overview describes text and image input, text output, multilingual capability, vision, tool use, adaptive thinking, and long context. Exact capabilities and limits vary by model.
- **Qwen ecosystem:** official Qwen documentation describes language and multimodal models with text, vision, audio, tool use, agent workflows, multilingual support, and different model sizes. The Qwen3 documentation lists dense and MoE model sizes and thinking/non-thinking modes for the described releases.
- **Catalog metadata:** LLM Directory reports over 12,500 model entries from 369 providers in its Dec 16, 2026 snapshot, with filters for reasoning, tool calling, modality, context, and provider. LLM Catalog provides comparable fields such as modality, capabilities, context, parameters, and pricing. These are directory records, not independently tested model results.

### POJINC capability tags

Use these normalized tags in a future machine-readable inventory:

- `text`, `reasoning`, `coding`, `tool_calling`, `structured_output`
- `web_search`, `file_search`, `computer_use`, `vision`
- `audio_input`, `audio_output`, `video_input`
- `image_generation`, `image_editing`, `video_generation`
- `embeddings`, `long_context`, `pdf_input`
- `open_weights`, `local_runtime`, `quantization`, `fine_tuning`
- `batch`, `prompt_cache`, `multilingual`, `offline`

### Audit method for a 1,000-model shortlist

1. Collect model IDs and provider names from public catalogs.
2. Deduplicate aliases and dated versions.
3. Read each model's official model card or provider specification.
4. Record only explicitly documented capabilities; use `unknown` where evidence is absent.
5. Mark each feature as `documented`, `tested`, or `not_supported`.
6. Do not claim a feature is tested unless a reproducible test was actually run.
7. Run the same POJINC task suite against accessible candidates, subject to provider terms, rate limits, and privacy constraints.
8. Rank candidates separately for local phone inference, PC inference, and hosted APIs.

### First POJINC model-selection implications

- The phone's limited RAM makes small quantized local models more realistic than large frontier models; measure actual memory before selecting.
- Use a local Qwen/NOVA.1 endpoint for offline chat only after the endpoint and model are verified on-device.
- Use a vision-capable model for screenshots; a text-only model cannot inspect pixels by itself.
- Use tool-calling models only through a permission-checked action broker. A model proposing an action does not authorize the action.
- Keep image/video/audio generation as optional user-space services, not kernel responsibilities.
- Maintain a fallback text-only mode so the operating system remains usable without online services.

### Official capability references

- OpenAI models: https://developers.openai.com/api/docs/models
- OpenAI tools: https://developers.openai.com/api/docs/guides/tools
- OpenAI model selection: https://developers.openai.com/api/docs/guides/model-selection
- Gemini models: https://docs.cloud.google.com/gemini/platform/models/google-models
- Gemini Studio capabilities: https://docs.cloud.google.com/gemini/platform/studio/capabilities
- Claude models: https://platform.claude.com/docs/en/models/overview
- Qwen model documentation: https://github.com/QwenLM/Qwen3
- LLM Directory: https://llmdir.com/
- LLM Catalog: https://llmcatalog.dev/



## Practical model-family research — 2026-12-17

This section records a first-pass comparison based on the providers' current public documentation. It is a documentation review, not a hands-on benchmark. Capabilities are not interchangeable across every model in a family.

### Provider and model-family findings

| Family / provider | Documented strengths | Important limits / notes | POJINC relevance |
|---|---|---|---|
| OpenAI GPT family | Text and image input across current models; reasoning levels; function tools, web search, file search and computer-use integrations on listed models. Separate image-generation, realtime voice, transcription and speech models are listed. | Tool support, reasoning controls, limits and availability vary by model and API/product. | Strong hosted option for coding/research agents; separate services can provide voice and image generation. |
| Anthropic Claude family | Text and image input, multilingual output, vision and tool use across the documented current lineup; adaptive thinking; long-context models; separate model tiers for high-capability, balanced and fast tasks. | The provider's model overview distinguishes latency, context, output limits and model-specific tool capabilities. | Useful candidate for long repository analysis, coding review and agentic workflows. |
| Google Gemini family | Function calling; Live API supports audio, image/video frames and text input with audio output; transcription, voice activity detection and tool use are documented. Gemini 3+ function responses can include images, PDFs and text; eligible Gemini 4 models support additional office/audio/video formats. | Features are model-specific. Function calling is a protocol: the application executes the function and returns its result; the model does not independently gain access to the user's device. | Useful for multimodal assistant features, voice, document and screen workflows. |
| Alibaba Qwen family | Qwen3 offers dense and MoE sizes, thinking/non-thinking variants, coding, reasoning, multilingual support (100+ languages/dialects), tool use and long context. Official docs describe local deployment through llama.cpp, Ollama, vLLM and SGLang; open weights are Apache 2.0 for the listed Qwen3 releases. | Model size strongly affects RAM/VRAM. Vision/audio support must be checked against the specific Qwen model card; do not infer it from text-only Qwen3. | A strong candidate family for NOVA.1's local-first architecture; benchmark the smallest viable model on target hardware. |
| DeepSeek family | Thinking mode with configurable effort; tool calls can be used with thinking mode; Responses API supports function calls and client-side tool search for documented models. | The tool is executed by the host application, not magically by the model. API state/history and reasoning fields have format-specific requirements. | Candidate for reasoning and coding orchestration, with a permission-controlled tool broker. |
| Mistral family | Generalist models for reasoning, coding, tool use and agent tasks; compact Ministral models include text/vision; OCR 4.1 extracts text, tables, images and layout from documents; Voxtral models cover transcription and speech generation. | OCR, audio, embedding and general chat are separate task-specialized models. Availability and lifecycle differ by version. | Good examples of a modular AI stack: choose a specialist for OCR/audio rather than forcing one model to do everything. |

### Cross-family capability map

Legend: "Documented" means the provider's public documentation describes the capability for at least some models in the family. It does not mean every model supports it or that POJINC has tested it.

| Capability | OpenAI | Claude | Gemini | Qwen | DeepSeek | Mistral |
|---|---|---|---|---|---|---|
| Text chat / multilingual | Documented | Documented | Documented | Documented | Documented | Documented |
| Reasoning / thinking controls | Documented | Documented | Documented | Documented | Documented | Documented |
| Coding | Documented | Documented | Documented | Documented | Documented | Documented |
| Function/tool use | Documented | Documented | Documented | Documented | Documented | Documented |
| Image understanding | Documented | Documented | Documented | Model-specific | Model-specific | Model-specific |
| Audio input/output | Dedicated models | Verify model/API | Live + dedicated models | Model-specific | Verify model/API | Voxtral family |
| Video input | Verify model/API | Verify model/API | Live / eligible models | Model-specific | Verify model/API | Model-specific |
| Image generation | Dedicated models | Not established by cited model overview | Separate models/services | Separate model families | Not established by cited docs | Separate model families |
| OCR / document extraction | File tools / model-specific | File/model-specific | PDF and document inputs | Model-specific | Not established by cited docs | Dedicated OCR 4.1 |
| Local open weights | Not for flagship GPT models | No | Gemma is a separate open-weight family | Yes for listed Qwen3 weights | Check exact model/license | Some model families |
| Long context | Yes, model-specific | Yes, up to 1M on listed models | Model-specific | Qwen3-2507 up to 256K, extendable to 1M for listed variants | Model-specific | Model-specific |

### What the research means for POJINC

1. Do not build one giant model integration. Build a model router and task-specific adapters.
2. Define capability metadata per exact model ID and version, not just provider/family.
3. Separate model output from action execution. Every tool call must pass through a permission broker with an allowlist, argument validation, confirmation for sensitive changes, and an audit log.
4. For NOVA.1, test local Qwen candidates by measured RAM, speed, Turkish quality, code correctness and license. A model that can be downloaded is not automatically practical on a phone.
5. Treat image, audio, video, OCR, embeddings and text reasoning as distinct capabilities that may require different models.
6. Keep a text-only fallback and offline mode. Cloud-only features must be labelled as online.
7. Add a repeatable benchmark set before declaring a model "best": same Turkish prompts, coding tasks, tool-call tasks, document/image samples, latency and peak memory.

### Primary documentation consulted

- OpenAI model catalog: https://developers.openai.com/api/docs/models
- OpenAI model selection: https://developers.openai.com/api/docs/guides/model-selection
- Anthropic model overview: https://platform.claude.com/docs/en/models/overview
- Google Gemini function calling: https://docs.cloud.google.com/gemini/platform/models/tools/function-calling
- Google Gemini Live API: https://docs.cloud.google.com/gemini/platform/models/live-api
- Qwen3 official repository: https://github.com/QwenLM/Qwen3
- DeepSeek tool calls: https://api-docs.deepseek.com/guides/tool_calls/
- DeepSeek thinking mode: https://api-docs.deepseek.com/guides/thinking_mode/
- Mistral model catalog: https://docs.mistral.ai/models
- Mistral OCR: https://docs.mistral.ai/studio/document-processing

### Research status

- Provider documentation reviewed in this pass: 6 model ecosystems.
- Model families compared: OpenAI, Claude, Gemini, Qwen, DeepSeek, Mistral.
- Capability categories compared: 10 in the cross-family table.
- Direct API tests performed in this pass: 0.
- Individual model records exhaustively reviewed: 0.
- Therefore this is a documented first-pass comparison, not a completed 1,000-model audit or a measured performance ranking.


## Model catalog feature inventory — 2026-12-17

This is a catalog-based feature inventory, not a benchmark and not a claim that each model was run.

### Catalog coverage observed

AI Craftbook's model index displayed 179 model entries from 30 providers. Its filters expose these feature counts in that snapshot:
- Reasoning: 98
- Tool calling: 100
- Structured output: 68
- Image understanding: 97
- Coding: 64
- Agentic workflows: 65
- Long context: 87
- Image generation: 20
- Video generation: 13
- Speech output: 14
- Transcription: 15
- Embeddings: 13
- Web search: 50
- Computer use: 39
- Fine-tuning: 19
- Batch API: 79
- Prompt caching: 69

Input/output modality counts displayed:
- Accepts text: 168; image: 125; audio: 42; video: 52; files: 23.
- Produces text: 131; image: 20; audio: 21; video: 13; embeddings: 13.
- 57 entries tagged open weights; 122 proprietary.
- 57 entries tagged self-hostable.
- Status labels included active, preview, limited access, deprecated and retired.

These are that directory's labels and snapshot counts. They are not universal market totals, do not prove each feature was independently tested, and can change as entries are updated.

### Examples of specialist roles found in the catalog

- Qwen3-Coder-Next: coding and agent workflows; tool calling; open-weight entry; 262K context listed.
- Qwen3-Embedding: text embeddings; multilingual query support listed; not a general chat model.
- Qwen-Image 3.0 Pro: image generation; not a general-purpose chat model.
- Qwen3.8-Omni-Flash: text, image, audio and video understanding; transcription capability listed.
- Amazon Nova Multimodal Embeddings: shared vector representations for text, documents, images, video and audio.
- Mistral OCR: specialist document extraction; keep distinct from general chat.
- Cohere Transcribe: speech-to-text specialist.
- FLUX 3 Image: image generation and editing.
- FLUX 3 Video / Seedance: video generation specialists.
- Eleven v4: text-to-speech; Scribe v2: speech-to-text.
- DeepSeek V4.1 Flash: text/image input, reasoning, coding and agent workflows as listed by the catalog.
- Claude Opus 5.5: reasoning, coding and long-running agentic work as listed by the catalog.

### Important interpretation

A model catalogue contains different kinds of AI:
1. General chat/reasoning models.
2. Coding models.
3. Vision-language models.
4. Audio transcription and speech generation models.
5. Image and video generation models.
6. Embedding and reranking models.
7. OCR/document extraction models.
8. Tool-using/agent-oriented models.

Do not compare a speech transcription model against a general chat model as if they solve the same task. Compare within task category, then choose specialists for a multi-model system.

### Source and methodology note

Catalog page reviewed: https://aicraftbook.com/models (179 entries, 30 providers as displayed during this review). The directory itself says model facts/limits/prices are sourced from provider documentation and its "when to use" notes are editorial opinions; it also says it does not run benchmarks or rank models. Catalog capability counts should therefore be treated as directory metadata, not independent test results.


## 1,000-model feature research — catalog source review (2026-12-17)

### New catalog sources inspected

1. **OneAtlas** — its public index reports 1,112 models, 88 labs, 312 providers and 9,432 API listings (page updated Dec 1, 2026). It exposes context length, output limit, modalities, reasoning, tool support, structured/JSON output, temperature support, weight openness, pricing, caching, intelligence score, release date and update date. Its aggregate capability coverage reports tool calling 69%, reasoning 54%, vision input 53%, and open weights 44%. These are directory-level aggregates, not an audit of 1,000 individual model cards.
   Source: https://oneatlas.dev/

2. **OpenRouter model catalog API** — official documentation describes a model-list endpoint whose records include model ID/name, description, context length, input/output modalities, open-weight flag, supported parameters, pricing and provider limits. This is a useful structured source for creating a deduplicated model inventory; API availability and exact fields can change.
   Source: https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties

3. **Hugging Face model cards** — official documentation explains that model cards can declare a task via `pipeline_tag` and a license, allowing task and license filtering. Model-card claims still need to be read and attributed to the exact repository/version.
   Source: https://huggingface.co/docs/hub/model-cards

4. **AI Models Catalog (wangruofeng007)** — its current insight page reports 1,894 catalog entries and task groupings for text/code, image/3D, video, speech, audio, retrieval and specialist tasks. The page says some capabilities are inferred from family documentation, so inferred tags must not be represented as individually confirmed facts.
   Source: https://ai-models.wangruofeng007.com/insights

5. **BuYaoAI global directory** — reports 3,027 model versions, 128 families, 48 developers and 300 models with official APIs (snapshot date Dec 12, 2026). It separates task categories, modalities, access, license and context. Version-level entries need deduplication before counting unique models.
   Source: https://buyaoai.com/en/models/

### Feature fields to extract for each of the 1,000 records

- Identity: exact model name, provider, model ID, version/release date, canonical family.
- Task: general chat, reasoning, coding, translation, summarization, extraction, OCR, embeddings, reranking, moderation, transcription, speech generation, image generation, video generation, 3D or specialist task.
- Input: text, image, audio, video, PDF/document, structured data.
- Output: text, tool call, image, audio, video, embedding, structured JSON.
- Behaviors: reasoning mode, tool/function calling, structured output, web grounding, computer-use integration, multilingual support.
- Scale: context window, maximum output, parameter count (only if published).
- Access: hosted API, downloadable weights, self-hosting/runtime support, quantization availability.
- Terms: license, commercial-use conditions, API availability, lifecycle status.
- Evidence: exact provider/model-card URL, evidence date, and status per field.

### Evidence labels (mandatory)

- `documented`: explicitly stated in the exact model's official documentation or model card.
- `catalog-listed`: present only as a third-party directory tag.
- `inferred`: inferred from family documentation; never treat as model-specific proof.
- `unknown`: no reliable evidence found.
- `not-supported`: official documentation explicitly says the feature is unsupported.

Do not collapse these labels into a single yes/no field. In particular, a provider's family-level feature does not prove every variant supports that feature.

### Current progress — honest count

- Catalogs with their structure and available feature fields inspected in this pass: 5.
- OneAtlas directory size observed: 1,112 model entries.
- BuYaoAI directory size observed: 3,027 model versions.
- AI Models Catalog directory size observed: 1,894 entries.
- **Exact individual model cards fully audited in this pass: 0.**
- **Therefore, the 1,000 individual-model feature audit is not complete yet.** The catalog totals establish that sufficiently large candidate pools exist; they do not mean 1,000 model records have already been read.

### Deduplication and audit sequence

1. Export candidate entries from a catalog/API.
2. Normalize provider IDs and model IDs; retain version suffixes when they represent distinct releases.
3. Remove only true duplicates and provider-routing aliases; preserve separately versioned models.
4. Read the exact model card/provider page for each selected record.
5. Fill each feature with its evidence label and source URL.
6. Keep third-party catalog tags separate from provider-confirmed claims.
7. Publish progress as audited record counts (for example, 100/1,000), not as catalog size.
8. Finish only when 1,000 distinct records have an evidence-backed feature row.



## Individual model-card inspection — first verified batch (2026-12-17)

The following six individual OneAtlas model detail pages were opened and their per-model capability sections inspected. This is a real model-level feature review, unlike aggregate directory counts. OneAtlas is a third-party catalog; fields below are transcribed as catalog-listed, not independently tested. Exact provider documentation should be cross-checked before deployment.

| Exact model ID | Provider | Context / max output | Input modalities | Reasoning | Tool calls | Structured output | Open weights |
|---|---|---:|---|---|---|---|---|
| `stepfun/step-5` | StepFun | 1,000,000 / 65,536 | Text, image, video | Yes; low/medium/high/xhigh/max | Yes | Yes | No |
| `zhipuai/glm-5.3-uncensored-tee` | Zhipu AI / Phala variant | 1,048,576 / 131,072 | Text only | Yes; low/high/max | Yes | Yes | Yes (catalog-listed) |
| `openai/gpt-6-astra-healthcare` | OpenAI | 1,050,000 / 128,000 | Text, image, PDF | Yes; low/medium/high/xhigh/max | Yes | Yes | No |
| `google/gemini-4-neon` | Google | 1,048,576 / 65,536 | Text, image, video, audio, PDF | Yes; low/medium/high/xhigh | Yes | Yes | No |
| `alibaba/qwen4-max` | Alibaba | 1,000,000 / 262,144 | Text, image, video, PDF | Yes; none/low/high/xhigh | Yes | Yes | No |
| `anthropic/claude-fable-5-2` | Anthropic | 1,000,000 / 128,000 | Text, image, PDF/file | Yes; low/medium/high/xhigh/max | Yes | Yes | No |

### Per-model notes

- **Step 5:** catalog description identifies agentic work, coding and professional tasks; page explicitly lists text/image/video input, reasoning controls, tools and structured output. Audio input/output are not listed in the provider comparison table.
- **GLM 5.3 Uncensored TEE:** this is a distinct hosted LoRA variant, not the base GLM release. The page describes text-only input, reasoning and tool calls, structured output, open weights, and a trusted-execution-environment deployment. Do not transfer these attributes to other GLM versions.
- **GPT-6 Astra Healthcare:** the catalog describes a clinical-question-focused harness and dedicated medical web-search index. The model page lists text/image/PDF input, reasoning, tool calls and structured output. This specialized harness should not be confused with every GPT model.
- **Gemini 4 Neon:** catalog lists text/image/video/audio/PDF input, text output, reasoning levels, tools and structured output. Its page includes separate benchmark/catalog scores; those are not hands-on tests performed by POJINC.
- **Qwen4 Max:** catalog lists text/image/video/PDF input, reasoning, tools and structured output; weights are marked closed for this exact Max model. Do not confuse it with open-weight Qwen variants.
- **Claude Fable 5.2:** catalog lists text/image/PDF input, reasoning, tools and structured output; open weights are marked unavailable. The catalog page also lists a web-search integration as a separately priced tool.

### Sources for the six inspected records

- https://oneatlas.dev/models/stepfun/step-5/
- https://oneatlas.dev/models/zhipuai/glm-5.3-uncensored-tee/
- https://oneatlas.dev/models/openai/gpt-6-astra-healthcare/
- https://oneatlas.dev/models/google/gemini-4-neon/
- https://oneatlas.dev/models/alibaba/qwen4-max/
- https://oneatlas.dev/models/anthropic/claude-fable-5-2/

### Audit counter

- Individual model detail pages opened and reviewed in this batch: **6**.
- Additional individual model rows visible in the catalog listing: 29+ candidates; these listing rows are not counted as full model-card audits.
- Completed individual model-card audits toward the requested 1,000: **6 / 1,000**.
- Remaining individual model-card audits: **994**.
- No model was queried, chatted with, or API-tested.
## POJINC'e aktarılacak özellikler — ilk altı modelden çıkarımlar (2026-12-17)

Bu bölüm model isimlerini POJINC'e kopyalamaz; incelenen üçüncü taraf katalog kayıtlarında görülen yetenekleri POJINC için uygulanabilir ürün gereksinimlerine dönüştürür. Kaynak kayıtların doğruluk seviyesi yukarıdaki tabloda belirtildiği gibi katalog-listelidir; aşağıdakiler POJINC tasarım önerileridir, mevcut sistemde tamamlanmış özellik iddiası değildir.

| Yetenek | POJINC'te önerilen karşılığı | Öncelik |
|---|---|---|
| Çoklu girdi türleri | Sohbette metin, görsel ve belge alımı; ses/video desteği ayrı modüller halinde | Yüksek |
| Akıl yürütme kontrolü | Basit / dengeli / derin seçenekleri; desteklemeyen modellerde seçeneği gizleme | Yüksek |
| Araç çağırma | İzinli araçlar için ortak araç şeması; her çağrıda kullanıcı onayı ve işlem kaydı | Yüksek |
| Yapılandırılmış çıktı | JSON şemasıyla doğrulanan yanıtlar; uygulama ve ajan görevlerinde kullanma | Yüksek |
| Uzun bağlam | Modelin gerçek sınırını sağlayıcı metadata'sından okuma; her model için ayrı limit | Orta |
| Yerel ve bulut modelleri | Aynı arayüz altında yerel ağırlıklar ve barındırılan modeller; erişim türünü açık gösterme | Yüksek |
| Uzmanlaşmış modeller | Kodlama, belge, görsel ve sağlık gibi görev etiketleri; uzmanlık iddiasını kaynakla doğrulama | Orta |

### Uygulama kuralları

1. **Tek tip model kartı:** ad, sağlayıcı, model kimliği, sürüm, desteklenen giriş/çıkışlar, bağlam sınırı, araç desteği, ağırlık erişimi, lisans ve kaynak URL'si.
2. **Yetenek bazında kanıt:** her alan `documented`, `catalog-listed`, `inferred`, `unknown` veya `not-supported` olarak işaretlenmeli. Katalog etiketi resmi destek gibi gösterilmemeli.
3. **Çalışma zamanı uyumluluğu:** model bir özelliği desteklediğini iddia etse bile POJINC adaptörü o özelliği gerçekten uygulamıyorsa arayüzde etkinleştirilmemeli.
4. **Güvenli araç katmanı:** dosya, ağ ve cihaz işlemleri izin listesiyle sınırlandırılmalı; önemli veya geri alınamaz işlemler öncesinde kullanıcıdan onay alınmalı.
5. **Kademeli geliştirme:** önce metin + yapılandırılmış çıktı + araç arayüzü; ardından görsel/belge; daha sonra ses ve video. Her aşama ayrı entegrasyon ve kabul kriteriyle izlenmeli.

### POJINC için sonuç

İlk altı katalog sayfasının ortak desenleri, tek bir dev model yerine **ortak model adaptörü + yetenek metadata'sı + güvenli araç katmanı** mimarisini destekliyor. Böylece POJINC farklı modelleri özelliklerine göre seçebilir; desteklenmeyen bir özelliği varmış gibi sunmaz. Bu öneriler araştırma notudur, henüz kodlanmış özellikler değildir.
