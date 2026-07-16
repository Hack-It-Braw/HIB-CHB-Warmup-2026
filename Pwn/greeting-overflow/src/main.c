#include <stdio.h>
#include <unistd.h>

void win(void) {
    puts("HIB{greet_and_smash}");
}

int main(void) {
    char name[32];

    setbuf(stdout, NULL);
    puts("Tell me your name:");
    read(0, name, 128);
    puts("Thanks!");
    return 0;
}
