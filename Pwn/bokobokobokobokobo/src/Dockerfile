FROM debian:bookworm-slim AS build

RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libc6-dev make \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /build
COPY main.c Makefile ./
RUN make

FROM debian:bookworm-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends socat \
    && rm -rf /var/lib/apt/lists/* \
    && useradd -m -u 1001 -s /usr/sbin/nologin ctf

WORKDIR /home/ctf
COPY --from=build /build/bokobokobokobokobo /home/ctf/bokobokobokobokobo
COPY run.sh /home/ctf/run.sh

RUN chown root:root /home/ctf/bokobokobokobokobo /home/ctf/run.sh \
    && chmod 0555 /home/ctf/bokobokobokobokobo /home/ctf/run.sh

USER ctf
EXPOSE 5000
CMD ["/home/ctf/run.sh"]
