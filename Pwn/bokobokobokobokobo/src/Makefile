CC ?= gcc
CFLAGS := -Wall -Wextra -O0 -fno-stack-protector -no-pie
LDFLAGS := -Wl,-z,relro

all: bokobokobokobokobo

bokobokobokobokobo: main.c
	$(CC) $(CFLAGS) -o $@ $< $(LDFLAGS)

clean:
	rm -f bokobokobokobokobo
