import os
import socketserver
import subprocess


HOST = "0.0.0.0"
PORT = 5000
BINARY = "/app/greeting-overflow"


class Handler(socketserver.BaseRequestHandler):
    def handle(self) -> None:
        chunks = []
        while True:
            data = self.request.recv(4096)
            if not data:
                break
            chunks.append(data)

        proc = subprocess.Popen(
            [BINARY],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            env=os.environ.copy(),
        )
        output, _ = proc.communicate(b"".join(chunks))
        self.request.sendall(output)


if __name__ == "__main__":
    with socketserver.ThreadingTCPServer((HOST, PORT), Handler) as server:
        server.allow_reuse_address = True
        server.serve_forever()
