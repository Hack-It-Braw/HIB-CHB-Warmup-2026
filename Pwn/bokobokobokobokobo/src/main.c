#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

__attribute__((naked, used))
void pop_rdi_ret(void) {
    __asm__("pop %rdi; ret;");
}

__attribute__((naked, used))
void pop_rsi_ret(void) {
    __asm__("pop %rsi; ret;");
}

void win(unsigned long first, unsigned long second) {
    const char *flag = getenv("GZCTF_FLAG");
    if (!flag) {
        flag = "HIB{bokobokobokobokobo_local}";
    }

    if (first == 0x626f6b6f626f6b6f && second == 0x626f6b6f626f6b6f) {
        puts(flag);
        return;
    }

    puts("wrong parameters");
}

void setup(void) {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

void vuln(void) {
    char buf[40];

    puts("bokobokobokobokobo");
    puts("say something:");
    read(0, buf, 160);
    puts("bye");
}

int main(void) {
    setup();
    vuln();
    return 0;
}
