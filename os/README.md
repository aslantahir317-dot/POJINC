# POJINC OS — x86_64 kernel development

This directory is the independent PC operating-system track. It is kept separate from the Android app and does not embed NOVA.1.

## Verified milestones

- Freestanding x86_64 kernel entry point.
- Limine boot protocol and bootable ISO generation.
- Serial diagnostics over COM1.
- Limine memory-map request and reporting of usable RAM.
- GitHub Actions QEMU smoke test confirms the kernel reaches its entry point and prints its boot banner.

## Current limits

This is an early kernel development build, **not a daily-use operating system**. It currently halts after boot diagnostics. It does not yet have a physical memory allocator, interrupt handling, process scheduler, filesystem, USB/Wi-Fi/GPU drivers, userspace, browser, installer, or hardware compatibility/security model. Do not install it over an existing operating system.

## Roadmap

1. Boot diagnostics and memory-map discovery.
2. Physical memory manager and kernel heap.
3. GDT/IDT, exception handlers and interrupt management.
4. Framebuffer console.
5. PCI discovery and basic storage support.
6. Read-only initramfs and minimal userspace.
7. Network stack and browser-capable userspace.
8. Installer, signed updates, and hardware compatibility testing.

Android remains the first development platform. The PC kernel is developed and tested independently in QEMU before any real-hardware testing.
