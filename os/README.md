# POJINC OS — x86_64 kernel development

This directory is the independent PC operating-system track. It is kept separate from the Android app and does not embed NOVA.1.

## Implemented milestones

- Freestanding x86_64 kernel entry point using the Limine boot protocol.
- Bootable ISO generation and QEMU boot smoke test.
- Serial diagnostics over COM1.
- Limine memory-map and HHDM requests.
- Usable physical memory discovery.
- Physical frame allocator: a page-sized intrusive free list over usable RAM.
- Allocator self-test that allocates three distinct 4 KiB frames, returns them, and checks the result in QEMU.
- Bootstrap kernel heap backed by a reserved 64 KiB kernel arena, with 16-byte alignment, first-fit allocation, block splitting/coalescing, and free validation.
- Heap self-test covering allocation, memory writes/reads, freeing, and block reuse.
- Interactive serial shell with `help`, `version`, `mem`, `heap`, and `clear` commands.

## Current limits

This is an early kernel development build, **not a daily-use operating system**. The physical-frame allocator is an early implementation and still needs stronger ownership/double-free protection. The bootstrap heap is limited to a reserved 64 KiB arena (16 pages); it does not yet return empty pages to the physical frame allocator. The shell currently runs over the emulated serial port; keyboard input, paging APIs, GDT/IDT, exception and interrupt handling, framebuffer console, PCI and storage drivers, filesystem, userspace, networking, browser, installer, and hardware compatibility/security testing. Do not install it over an existing operating system.

## Roadmap

1. Harden physical frame allocator and kernel heap (bounds checks, larger allocations, stress tests).
2. GDT/IDT, exception handlers and interrupt management.
3. Virtual-memory mapping and page-table management.
4. Framebuffer console.
5. PCI discovery and basic storage support.
6. Read-only initramfs and minimal userspace.
7. Network stack and browser-capable userspace.
8. Installer, signed updates, and hardware compatibility testing.

Android remains the first development platform. The PC kernel is developed and tested independently in QEMU before any real-hardware testing.
