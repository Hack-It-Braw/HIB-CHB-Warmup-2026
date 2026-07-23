from pwn import *
p = remote('localhost', 4351)
print(p.recvuntil(b'Answer: ').decode())
answers = [
    '172.18.0.1',
    '172.26.11.60',
    'CVE-2025-55182',
    'id',
    'semoga_2byte_cepat_dapat_intern',
    '/tmp/malware',
    'T1098.004'
]

for answer in answers:
    p.sendline(answer.encode())
    response = p.recv().decode()
    print(response)
print(p.recvall().decode())
