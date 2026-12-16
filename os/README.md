# POJINC OS — x86_64 kernel prototype

This directory is a separate PC operating-system track. It does not replace the Android app and does not embed NOVA.1.

## Current milestone

- Freestanding x86_64 kernel entry point
- Limine boot protocol
- Early serial-console output on COM1

This is an early boot proof, **not a daily-use operating system**. It has no scheduler, virtual memory manager, filesystem, USB/Wi-Fi/GPU drivers, userspace, installer, or security model. Do not install it over an existing operating system.

## Roadmap

1. Bootable kernel and serial diagnostics.
2. GDT/IDT, exceptions and interrupts.
3. Physical and virtual memory management.
4. PCI discovery and storage drivers.
5. Read-only initramfs and minimal userspace.
6. Network stack and browser-capable userspace.
7. Installer, signed updates, and hardware compatibility testing.

Android remains the first development platform. The PC kernel is developed and tested independently in QEMU before real-hardware testing.
