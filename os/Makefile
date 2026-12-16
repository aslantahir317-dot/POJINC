CROSS ?= x86_64-linux-gnu-
CC := $(CROSS)gcc
LD := $(CROSS)ld
CFLAGS := -std=gnu11 -O2 -Wall -Wextra -Werror -ffreestanding -fno-stack-protector -fno-pic -fno-pie -mno-red-zone -mcmodel=kernel -m64
BUILD := build

.PHONY: all clean
all: $(BUILD)/pojinc-kernel.elf

$(BUILD):
	mkdir -p $(BUILD)

$(BUILD)/kernel.o: kernel/kernel.c | $(BUILD)
	$(CC) $(CFLAGS) -c $< -o $@

$(BUILD)/pojinc-kernel.elf: $(BUILD)/kernel.o kernel/linker.ld
	$(LD) -nostdlib -static -z max-page-size=0x1000 -T kernel/linker.ld -o $@ $(BUILD)/kernel.o

clean:
	rm -rf $(BUILD)
