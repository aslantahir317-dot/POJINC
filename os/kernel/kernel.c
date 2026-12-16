#include <stdint.h>

#define COM1 0x3F8
#define LIMINE_COMMON_MAGIC_0 0xc7b1dd30df4c8b88
#define LIMINE_COMMON_MAGIC_1 0x0a82e883a194f07b
#define LIMINE_MEMMAP_REQUEST_ID_0 0x67cf3d9d378a806f
#define LIMINE_MEMMAP_REQUEST_ID_1 0xe304acdfc50c3c62
#define LIMINE_MEMMAP_USABLE 0

struct limine_memmap_entry {
    uint64_t base;
    uint64_t length;
    uint64_t type;
};

struct limine_memmap_response {
    uint64_t revision;
    uint64_t entry_count;
    struct limine_memmap_entry **entries;
};

struct limine_memmap_request {
    uint64_t id[4];
    uint64_t revision;
    struct limine_memmap_response *response;
};

__attribute__((used, section(".limine_requests_start")))
static volatile uint64_t limine_start_marker[] = {
    0xf6b8f4b39de7d1ae, 0xfab91a6940fcb9cf,
    0x785c6ed015d3e316, 0x181e920a7852b9d9
};

__attribute__((used, section(".limine_requests")))
static volatile uint64_t limine_base_revision[] = {
    0xf9562b2d5c95a6c8, 0x6a7b384944536bdc, 3
};

__attribute__((used, section(".limine_requests")))
static volatile struct limine_memmap_request memmap_request = {
    .id = {
        LIMINE_COMMON_MAGIC_0,
        LIMINE_COMMON_MAGIC_1,
        LIMINE_MEMMAP_REQUEST_ID_0,
        LIMINE_MEMMAP_REQUEST_ID_1
    },
    .revision = 0,
    .response = 0
};

__attribute__((used, section(".limine_requests_end")))
static volatile uint64_t limine_end_marker[] = {
    0xadc0e0531bb10d03, 0x9572709f31764c62
};

static inline void outb(uint16_t port, uint8_t value) {
    __asm__ volatile ("outb %0, %1" : : "a"(value), "Nd"(port));
}

static inline uint8_t inb(uint16_t port) {
    uint8_t value;
    __asm__ volatile ("inb %1, %0" : "=a"(value) : "Nd"(port));
    return value;
}

static void serial_init(void) {
    outb(COM1 + 1, 0);
    outb(COM1 + 3, 0x80);
    outb(COM1, 3);
    outb(COM1 + 1, 0);
    outb(COM1 + 3, 3);
    outb(COM1 + 2, 0xC7);
    outb(COM1 + 4, 0x0B);
}

static void serial_char(char value) {
    while ((inb(COM1 + 5) & 0x20) == 0) {
    }
    outb(COM1, (uint8_t)value);
}

static void serial_text(const char *value) {
    while (*value) {
        serial_char(*value++);
    }
}

static void serial_u64(uint64_t value) {
    char digits[20];
    unsigned int count = 0;

    if (value == 0) {
        serial_char('0');
        return;
    }

    while (value > 0 && count < sizeof(digits)) {
        digits[count++] = (char)('0' + (value % 10));
        value /= 10;
    }

    while (count > 0) {
        serial_char(digits[--count]);
    }
}

static void report_memory_map(void) {
    struct limine_memmap_response *response = memmap_request.response;
    uint64_t usable_bytes = 0;

    if (response == 0 || response->entries == 0) {
        serial_text("Memory map: unavailable\r\n");
        return;
    }

    for (uint64_t i = 0; i < response->entry_count; ++i) {
        struct limine_memmap_entry *entry = response->entries[i];
        if (entry != 0 && entry->type == LIMINE_MEMMAP_USABLE) {
            if (UINT64_MAX - usable_bytes < entry->length) {
                usable_bytes = UINT64_MAX;
                break;
            }
            usable_bytes += entry->length;
        }
    }

    serial_text("Memory map entries: ");
    serial_u64(response->entry_count);
    serial_text("\r\nUsable RAM (MiB): ");
    serial_u64(usable_bytes / (1024 * 1024));
    serial_text("\r\n");
}

__attribute__((noreturn))
void _start(void) {
    __asm__ volatile ("cli");
    serial_init();
    serial_text("\r\nPOJINC OS kernel booted.\r\n");
    serial_text("Architecture: x86_64 | Boot: Limine\r\n");
    report_memory_map();
    serial_text("Kernel stage: boot diagnostics.\r\n");
    for (;;) {
        __asm__ volatile ("hlt");
    }
}
