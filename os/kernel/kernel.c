#include <stdint.h>
#define COM1 0x3F8

__attribute__((used, section(".limine_requests_start")))
static volatile uint64_t limine_start_marker[] = {
  0xf6b8f4b39de7d1ae, 0xfab91a6940fcb9cf,
  0x785c6ed015d3e316, 0x181e920a7852b9d9
};
__attribute__((used, section(".limine_requests")))
static volatile uint64_t limine_base_revision[] = {
  0xf9562b2d5c95a6c8, 0x6a7b384944536bdc, 3
};
__attribute__((used, section(".limine_requests_end")))
static volatile uint64_t limine_end_marker[] = {
  0xadc0e0531bb10d03, 0x9572709f31764c62
};
#define VGA ((volatile uint16_t*)0xB8000)
static inline void outb(uint16_t p,uint8_t v){__asm__ volatile("outb %0, %1"::"a"(v),"Nd"(p));}
static inline uint8_t inb(uint16_t p){uint8_t v;__asm__ volatile("inb %1, %0":"=a"(v):"Nd"(p));return v;}
static void serial_init(void){outb(COM1+1,0);outb(COM1+3,0x80);outb(COM1,3);outb(COM1+1,0);outb(COM1+3,3);outb(COM1+2,0xC7);outb(COM1+4,0x0B);}
static void serial_char(char c){while((inb(COM1+5)&0x20)==0){}outb(COM1,(uint8_t)c);}
static void serial_text(const char*s){while(*s)serial_char(*s++);}
__attribute__((noreturn)) void _start(void){__asm__ volatile("cli");serial_init();serial_text("\r\nPOJINC OS kernel booted.\r\nArchitecture: x86_64 | Boot: Limine\r\nEarly kernel console only; drivers are not ready.\r\n");for(;;)__asm__ volatile("hlt");}
