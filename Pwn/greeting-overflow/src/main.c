#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

void win(void) {
    const char *flag = getenv("GZCTF_FLAG");
    if (!flag) {
        flag = "HIB{greeting_overflow_local}";
    }
    puts(flag);
}

int main(void) {
    char name[32];

    setbuf(stdout, NULL);
    puts("Tell me your name:");
    read(0, name, 128);
    puts("Thanks!");
    return 0;
}
