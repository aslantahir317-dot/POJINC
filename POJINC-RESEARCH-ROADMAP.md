# POJINC Research & Engineering Roadmap

> Status: planning document  
> Target branch: `pojinc-os-independent`  
> Last updated: 2026-12-17

This document turns the POJINC research discussion into an actionable engineering backlog. It is a proposal, not a claim that every listed feature already exists or has been tested.

## Product direction

POJINC is intended to become an independently bootable operating system for x86_64 PCs, with an Android companion/prototype as a separate delivery target. Its long-term design combines:

- A small, independently developed kernel.
- Hardware abstraction and device drivers.
- A user-space service and application environment.
- A graphical desktop and command-line interface.
- A local-first AI service built around NOVA.1/Qwen, with optional online providers.
- Strong isolation, explicit permissions, backups, and repeatable tests.

An Android app cannot replace the Android kernel or boot directly as a PC operating system. The Android build and the PC OS are therefore separate targets that can share selected UI, protocol, and AI components.

## Architecture proposal

```text
POJINC Desktop / Shell
  Window manager | Settings | Files | Terminal | Apps
                 |
User-space services
  VFS | Network | Audio | Graphics | Package manager
  NOVA.1 service | AI router | Memory | App builder
                 |
System-call boundary
                 |
POJINC kernel
  Scheduler | Virtual memory | Interrupts | IPC
  Physical memory manager | Kernel heap | Drivers
                 |
Hardware
  CPU | RAM | Storage | Display | Input | Network
```

The AI service must run outside the kernel. AI-generated code must be built and tested in a restricted environment, with user approval before privileged or destructive actions.

## Research-derived design principles

1. **Small verified steps:** implement one subsystem at a time and require a reproducible test before depending on it.
2. **Separation of concerns:** keep drivers, kernel mechanisms, user-space services, UI, and AI orchestration in distinct modules.
3. **Local-first operation:** core boot, files, terminal, and basic apps must work without internet. Online AI providers are optional.
4. **Model routing:** select a model by task, capability, availability, privacy, and resource limits; never assume every provider is available.
5. **Tool safety:** use allowlisted tools, scoped permissions, audit logs, and confirmation for consequential actions.
6. **Portability:** isolate architecture-specific code and document hardware support explicitly.
7. **Recovery:** preserve known-good builds and provide a recovery path before automatic updates.

## 50-item engineering backlog

Items are proposals until implemented and tested.

### A. Kernel and memory

- [ ] 01. Audit the existing boot path and record a known-good QEMU baseline.
- [ ] 02. Harden the physical memory manager (PMM), including alignment and range validation.
- [ ] 03. Add double-free detection and allocator diagnostics.
- [ ] 04. Complete and test the kernel heap allocator.
- [ ] 05. Implement virtual memory and page-table management.
- [ ] 06. Add kernel/user memory protection.
- [ ] 07. Add interrupt descriptor table (IDT) and exception handlers.
- [ ] 08. Add a programmable timer and monotonic clock.
- [ ] 09. Implement a preemptive scheduler.
- [ ] 10. Define system calls and a user/kernel boundary.

### B. Files, processes, and applications

- [ ] 11. Define a VFS interface.
- [ ] 12. Add an initial RAM filesystem for early boot.
- [ ] 13. Add persistent storage support after block-device drivers exist.
- [ ] 14. Define file metadata and permission semantics.
- [ ] 15. Define a documented executable format and loader.
- [ ] 16. Add process creation and termination.
- [ ] 17. Add inter-process communication (IPC).
- [ ] 18. Add a package format and package manager.
- [ ] 19. Add application install, update, and uninstall flows.
- [ ] 20. Add recovery and rollback support.

### C. Hardware and user interface

- [ ] 21. Define a hardware abstraction layer (HAL).
- [ ] 22. Add framebuffer discovery and validated display output.
- [ ] 23. Add keyboard input support.
- [ ] 24. Add mouse or pointing-device support.
- [ ] 25. Define a graphics and windowing API.
- [ ] 26. Build a basic desktop shell.
- [ ] 27. Build a file manager.
- [ ] 28. Build a terminal with a documented command interface.
- [ ] 29. Add settings and system-information applications.
- [ ] 30. Add accessibility and localization foundations.

### D. Networking and system services

- [ ] 31. Define network-device driver interfaces.
- [ ] 32. Implement or integrate an appropriately licensed Ethernet driver.
- [ ] 33. Implement an IPv4/IPv6 networking foundation.
- [ ] 34. Add DNS resolution.
- [ ] 35. Add TLS through a maintained, appropriately licensed implementation.
- [ ] 36. Add a browser integration strategy (initially user-space, not kernel code).
- [ ] 37. Add download and update services with integrity checks.
- [ ] 38. Add local-network discovery and sharing with explicit permissions.
- [ ] 39. Define offline behavior for all core services.
- [ ] 40. Add optional, encrypted backup and restore.

### E. NOVA.1 and AI services

- [ ] 41. Define a stable local NOVA.1 service API.
- [ ] 42. Add model discovery, loading, and resource-limit reporting.
- [ ] 43. Add an AI router for local and optional online models.
- [ ] 44. Add persistent, user-controlled project memory.
- [ ] 45. Add a research agent that cites sources and records uncertainty.
- [ ] 46. Add a coding agent that proposes patches rather than silently changing protected files.
- [ ] 47. Add a build/test agent that runs in a restricted workspace.
- [ ] 48. Add a visual-analysis interface for screenshots and UI diagnostics.
- [ ] 49. Add an app-building pipeline with reproducible builds and test reports.
- [ ] 50. Add a permissioned computer-control service with confirmation and an audit log.

## Milestones and acceptance criteria

### Milestone 0 — Stabilize the current kernel
- Build the kernel and ISO reproducibly in CI.
- Boot under QEMU without hanging.
- PMM self-test passes.
- Heap allocation, write/read, free, and reuse tests pass.
- CI fails if any required boot marker is missing.

### Milestone 1 — Kernel foundations
- Virtual memory mappings are validated.
- Exceptions are reported without silent hangs.
- Timer interrupts work.
- Scheduler switches between at least two kernel tasks.
- Tests cover boundary conditions and invalid requests.

### Milestone 2 — User-space foundation
- System calls are versioned and documented.
- A minimal user process can start, use basic system calls, and exit.
- VFS works against the initial RAM filesystem.
- A terminal can launch a small user-space program.

### Milestone 3 — Usable computer
- Display and keyboard work on documented target hardware.
- Files can be created, read, and listed.
- A basic desktop shell launches.
- Recovery can restore a known-good system image.

### Milestone 4 — Connected system
- Supported network hardware is documented.
- DNS and secure connections pass tests.
- Updates verify integrity and support rollback.
- Core features remain usable offline.

### Milestone 5 — NOVA.1 integration
- NOVA.1 can be reached through a stable local API.
- Model availability and memory usage are visible.
- AI actions are permission-scoped and logged.
- Generated code is tested in isolation and requires approval before installation.

## Immediate next tasks

Do these in order; do not start later milestones until earlier acceptance checks pass:

1. Inspect the current kernel, heap, and QEMU workflow on `pojinc-os-independent`.
2. Run the current CI workflow and capture the full failing log if it fails.
3. Fix the first reproducible failure; do not mask it by weakening the test.
4. Make PMM and heap tests deterministic.
5. Add exception reporting and a timer only after memory tests pass.
6. Keep the Android prototype separate from the bootable PC OS.

## External technical references

These are starting points for implementation research, not endorsements to copy code without reviewing its license and compatibility.

- [Linux kernel memory-management documentation](https://docs.kernel.org/mm/)
- [Limine bootloader repository](https://github.com/limine-bootloader/limine)
- [SerenityOS source repository](https://github.com/SerenityOS/serenity)
- [Qwen model family](https://github.com/QwenLM/Qwen3)
- [OpenAI API model documentation](https://developers.openai.com/api/docs/models)
- [Anthropic model documentation](https://platform.claude.com/docs/en/about-claude/models/overview)
- [Gemini model documentation](https://ai.google.dev/gemini-api/docs/models)
- [DeepSeek tool-calling documentation](https://api-docs.deepseek.com/guides/tool_calls/)

## Important scope and honesty notes

- POJINC is an early development project, not yet a complete operating system.
- A successful QEMU boot does not prove compatibility with physical PCs.
- A WebView Android APK is not the same thing as a bootable PC OS.
- The local NOVA.1 model is not bundled in the small Android shell unless model weights and a compatible runtime are explicitly packaged and tested.
- Each subsystem must be checked against upstream licenses before code is reused.
- Do not claim a feature is complete until its build and acceptance tests pass.
