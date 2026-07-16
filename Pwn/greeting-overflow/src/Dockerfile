FROM python:3.12-alpine

RUN apk add --no-cache build-base

WORKDIR /app

COPY main.c /app/main.c
COPY server.py /app/server.py

RUN gcc -fno-stack-protector -no-pie -z execstack -o /app/greeting-overflow /app/main.c

EXPOSE 5000

CMD ["python", "/app/server.py"]
