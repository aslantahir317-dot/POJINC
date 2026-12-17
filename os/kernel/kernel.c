#include <stdint.h>

#define COM1 0x3F8
#define PAGE_SIZE 4096ULL
#define MIN_USABLE_ADDRESS 0x100000ULL
#define LIMINE_COMMON_MAGIC_0 0xc7b1dd30df4c8b88
#define LIMINE_COMMON_MAGIC_1 0x0a82e883a194f07b
#define LIMINE_MEMMAP_REQUEST_ID_0 0x67cf3d9d378a806f
#define LIMINE_MEMMAP_REQUEST_ID_1 0xe304acdfc50c3c62
#define LIMINE_HHDM_REQUEST_ID_0 0x48dcf1cb8ad2b852
#define LIMINE_HHDM_REQUEST_ID_1 0x63984e959a98244b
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

struct limine_hhdm_response {
    uint64_t revision;
    uint64_t offset;
};

struct limine_hhdm_request {
    uint64_t id[4];
    uint64_t revision;
    struct limine_hhdm_response *response;
};

struct free_frame {
    struct free_frame *next;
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
    .id = { LIMINE_COMMON_MAGIC_0, LIMINE_COMMON_MAGIC_1,
            LIMINE_MEMMAP_REQUEST_ID_0, LIMINE_MEMMAP_REQUEST_ID_1 },
    .revision = 0,
    .response = 0
};

__attribute__((used, section(".limine_requests")))
static volatile struct limine_hhdm_request hhdm_request = {
    .id = { LIMINE_COMMON_MAGIC_0, LIMINE_COMMON_MAGIC_1,
            LIMINE_HHDM_REQUEST_ID_0, LIMINE_HHDM_REQUEST_ID_1 },
    .revision = 0,
    .response = 0
};

__attribute__((used, section(".limine_requests_end")))
static volatile uint64_t limine_end_marker[] = {
    0xadc0e0531bb10d03, 0x9572709f31764c62
};

static struct free_frame *free_list;
static uint64_t free_frame_count;
static uint64_t hhdm_offset;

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

static uint64_t align_up(uint64_t value, uint64_t alignment) {
    if (value > UINT64_MAX - (alignment - 1)) {
        return 0;
    }
    return (value + alignment - 1) & ~(alignment - 1);
}

static void *physical_to_hhdm(uint64_t physical_address) {
    if (physical_address > UINT64_MAX - hhdm_offset) {
        return 0;
    }
    return (void *)(uintptr_t)(hhdm_offset + physical_address);
}

static void frame_push(uint64_t physical_address) {
    struct free_frame *frame = physical_to_hhdm(physical_address);
    if (frame == 0) {
        return;
    }
    frame->next = free_list;
    free_list = frame;
    ++free_frame_count;
}

static uint64_t frame_alloc(void) {
    if (free_list == 0) {
        return 0;
    }
    struct free_frame *frame = free_list;
    free_list = frame->next;
    --free_frame_count;
    return (uint64_t)(uintptr_t)frame - hhdm_offset;
}

static int frame_free(uint64_t physical_address) {
    if (physical_address < MIN_USABLE_ADDRESS ||
        (physical_address & (PAGE_SIZE - 1)) != 0 ||
        physical_address > UINT64_MAX - hhdm_offset) {
        return 0;
    }
    frame_push(physical_address);
    return 1;
}

static int memory_init(void) {
    struct limine_memmap_response *map = memmap_request.response;
    struct limine_hhdm_response *hhdm = hhdm_request.response;

    if (map == 0 || map->entries == 0 || hhdm == 0) {
        return 0;
    }

    hhdm_offset = hhdm->offset;
    free_list = 0;
    free_frame_count = 0;

    for (uint64_t i = 0; i < map->entry_count; ++i) {
        struct limine_memmap_entry *entry = map->entries[i];
        if (entry == 0 || entry->type != LIMINE_MEMMAP_USABLE ||
            entry->length == 0 || entry->base > UINT64_MAX - entry->length) {
            continue;
        }

        uint64_t start = entry->base;
        uint64_t end = entry->base + entry->length;
        if (start < MIN_USABLE_ADDRESS) {
            start = MIN_USABLE_ADDRESS;
        }
        start = align_up(start, PAGE_SIZE);
        end &= ~(PAGE_SIZE - 1);

        if (start == 0 || end <= start) {
            continue;
        }

        for (uint64_t address = start; address < end; address += PAGE_SIZE) {
            frame_push(address);
            if (address > UINT64_MAX - PAGE_SIZE) {
                break;
            }
        }
    }
    return free_frame_count != 0;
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
        if (entry != 0 && entry->type == LIMINE_MEMMAP_USABLE &&
            UINT64_MAX - usable_bytes >= entry->length) {
            usable_bytes += entry->length;
        }
    }

    serial_text("Memory map entries: ");
    serial_u64(response->entry_count);
    serial_text("\r\nUsable RAM (MiB): ");
    serial_u64(usable_bytes / (1024 * 1024));
    serial_text("\r\n");
}


#define HEAP_ALIGNMENT 16ULL

struct heap_block {
    uint64_t size;
    uint64_t free;
    struct heap_block *next;
} __attribute__((aligned(16)));

struct heap_page {
    struct heap_page *next;
    struct heap_block *first;
} __attribute__((aligned(16)));

static struct heap_page *heap_pages;
static uint64_t heap_page_count;
#define HEAP_MAX_PAGES 16ULL
static uint8_t heap_storage[HEAP_MAX_PAGES * PAGE_SIZE] __attribute__((aligned(4096)));
static uint64_t heap_allocations;

static uint64_t heap_align_size(uint64_t size) {
    if (size > UINT64_MAX - (HEAP_ALIGNMENT - 1)) {
        return 0;
    }
    return (size + HEAP_ALIGNMENT - 1) & ~(HEAP_ALIGNMENT - 1);
}

static struct heap_page *heap_add_page(void) {
    serial_text("heap page: enter\r\n");
    if (heap_page_count >= HEAP_MAX_PAGES) {
        return 0;
    }

    struct heap_page *page = (struct heap_page *)
        (heap_storage + heap_page_count * PAGE_SIZE);

    serial_text("heap page: metadata\r\n");
    page->next = heap_pages;
    page->first = (struct heap_block *)((uint8_t *)page + sizeof(*page));

    uint64_t overhead = sizeof(*page) + sizeof(struct heap_block);
    page->first->size = PAGE_SIZE - overhead;
    page->first->free = 1;
    page->first->next = 0;

    heap_pages = page;
    ++heap_page_count;
    serial_text("heap page: ready\r\n");
    return page;
}

static void *heap_alloc(uint64_t requested_size) {
    if (requested_size == 0) {
        return 0;
    }

    serial_text("heap alloc: align\r\n");
    uint64_t size = heap_align_size(requested_size);
    if (size == 0 || size > PAGE_SIZE - sizeof(struct heap_page) -
                                  sizeof(struct heap_block)) {
        return 0;
    }

    serial_text("heap alloc: scan\r\n");
    for (;;) {
        for (struct heap_page *page = heap_pages; page != 0; page = page->next) {
            for (struct heap_block *block = page->first; block != 0;
                 block = block->next) {
                if (!block->free || block->size < size) {
                    continue;
                }

                uint64_t remaining = block->size - size;
                if (remaining >= sizeof(struct heap_block) + HEAP_ALIGNMENT) {
                    struct heap_block *split = (struct heap_block *)
                        ((uint8_t *)(block + 1) + size);
                    split->size = remaining - sizeof(struct heap_block);
                    split->free = 1;
                    split->next = block->next;
                    block->next = split;
                    block->size = size;
                }

                block->free = 0;
                ++heap_allocations;
                return (void *)(block + 1);
            }
        }

        if (heap_add_page() == 0) {
            return 0;
        }
    }
}

static int heap_free(void *pointer) {
    if (pointer == 0) {
        return 1;
    }

    for (struct heap_page *page = heap_pages; page != 0; page = page->next) {
        for (struct heap_block *block = page->first; block != 0;
             block = block->next) {
            if ((void *)(block + 1) != pointer) {
                continue;
            }
            if (block->free) {
                return 0;
            }

            block->free = 1;
            if (heap_allocations != 0) {
                --heap_allocations;
            }

            struct heap_block *current = page->first;
            while (current != 0 && current->next != 0) {
                if (current->free && current->next->free) {
                    current->size += sizeof(struct heap_block) +
                                     current->next->size;
                    current->next = current->next->next;
                } else {
                    current = current->next;
                }
            }
            return 1;
        }
    }
    return 0;
}

static void test_kernel_heap(void) {
    heap_pages = 0;
    heap_page_count = 0;
    heap_allocations = 0;
    serial_text("Heap test: begin\r\n");
    uint8_t *first = heap_alloc(100);
    serial_text("Heap test: first allocation returned\\r\\n");
    uint8_t *second = heap_alloc(300);
    serial_text("Heap test: second allocation returned\\r\\n");

    if (first == 0 || second == 0 || first == second) {
        serial_text("Kernel heap self-test: FAIL (allocation)\r\n");
        return;
    }

    for (uint64_t i = 0; i < 100; ++i) {
        first[i] = (uint8_t)i;
    }
    for (uint64_t i = 0; i < 300; ++i) {
        second[i] = (uint8_t)(i ^ 0x5A);
    }

    int data_ok = 1;
    for (uint64_t i = 0; i < 100; ++i) {
        if (first[i] != (uint8_t)i) data_ok = 0;
    }
    for (uint64_t i = 0; i < 300; ++i) {
        if (second[i] != (uint8_t)(i ^ 0x5A)) data_ok = 0;
    }

    int freed_first = heap_free(first);
    int freed_second = heap_free(second);
    void *reused = heap_alloc(256);
    int freed_reused = heap_free(reused);

    if (data_ok && freed_first && freed_second && reused != 0 &&
        freed_reused && heap_allocations == 0) {
        serial_text("Kernel heap self-test: PASS (allocate/write/free/reuse)\r\n");
        serial_text("Heap pages: ");
        serial_u64(heap_page_count);
        serial_text("\r\n");
    } else {
        serial_text("Kernel heap self-test: FAIL (data/free/reuse)\r\n");
    }
}


static int serial_ready(void) {
    return (inb(COM1 + 5) & 1) != 0;
}

static char *serial_read_line(char *buffer, uint64_t capacity) {
    uint64_t length = 0;
    if (capacity < 2) return 0;

    for (;;) {
        if (!serial_ready()) {
            __asm__ volatile ("pause");
            continue;
        }

        char ch = (char)inb(COM1);
        if (ch == '\r' || ch == '\n') {
            serial_text("\r\n");
            buffer[length] = 0;
            return buffer;
        }
        if ((ch == 8 || ch == 127) && length > 0) {
            --length;
            serial_text("\b \b");
            continue;
        }
        if (ch >= 32 && ch <= 126 && length + 1 < capacity) {
            buffer[length++] = ch;
            serial_char(ch);
        }
    }
}

static int text_equals(const char *left, const char *right) {
    while (*left && *right && *left == *right) {
        ++left;
        ++right;
    }
    return *left == 0 && *right == 0;
}

static void shell_execute(const char *command) {
    if (text_equals(command, "help")) {
        serial_text("Commands: help, version, mem, heap, clear\r\n");
    } else if (text_equals(command, "version")) {
        serial_text("POJINC OS x86_64 development kernel\r\n");
    } else if (text_equals(command, "mem")) {
        serial_text("Free physical frames: ");
        serial_u64(free_frame_count);
        serial_text("\r\n");
    } else if (text_equals(command, "heap")) {
        serial_text("Heap pages: ");
        serial_u64(heap_page_count);
        serial_text(" | Active allocations: ");
        serial_u64(heap_allocations);
        serial_text("\r\n");
    } else if (text_equals(command, "clear")) {
        serial_text("\033[2J\033[H");
    } else if (command[0] != 0) {
        serial_text("Unknown command. Type help.\r\n");
    }
}

static __attribute__((noreturn)) void kernel_shell(void) {
    char input[96];
    serial_text("POJINC shell ready. Type help.\r\n");
    for (;;) {
        serial_text("pojinc> ");
        if (serial_read_line(input, sizeof(input)) != 0) {
            shell_execute(input);
        }
    }
}

static void test_frame_allocator(void) {
    uint64_t first = frame_alloc();
    uint64_t second = frame_alloc();
    uint64_t third = frame_alloc();

    if (first == 0 || second == 0 || third == 0 ||
        first == second || first == third || second == third) {
        serial_text("PMM self-test: FAIL (allocation)\r\n");
        return;
    }

    if (!frame_free(first) || !frame_free(second) || !frame_free(third)) {
        serial_text("PMM self-test: FAIL (free)\r\n");
        return;
    }

    serial_text("PMM self-test: PASS (3 frames allocated and freed)\r\n");
    serial_text("Free physical frames: ");
    serial_u64(free_frame_count);
    serial_text("\r\n");
}

__attribute__((noreturn))
void _start(void) {
    __asm__ volatile ("cli");
    serial_init();
    serial_text("\r\nPOJINC OS kernel booted.\r\n");
    serial_text("Architecture: x86_64 | Boot: Limine\r\n");
    report_memory_map();

    if (memory_init()) {
        serial_text("Physical memory manager: READY\r\n");
        test_frame_allocator();
        test_kernel_heap();
    } else {
        serial_text("Physical memory manager: FAILED (Limine map/HHDM unavailable)\r\n");
    }

    serial_text("Kernel stage: physical frame allocator + kernel heap.\r\n");
    kernel_shell();
}
