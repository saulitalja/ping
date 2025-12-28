import socket
import struct
import time
import os

ICMP_ECHO_REQUEST = 8

def checksum(data):
    s = 0
    for i in range(0, len(data), 2):
        part = data[i] + (data[i+1] << 8 if i+1 < len(data) else 0)
        s += part
    s = (s >> 16) + (s & 0xffff)
    s += (s >> 16)
    return ~s & 0xffff

def ping(dest_addr):
    sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
    pid = os.getpid() & 0xFFFF

    header = struct.pack("!BBHHH", ICMP_ECHO_REQUEST, 0, 0, pid, 1)
    payload = b"ping"
    chk = checksum(header + payload)
    header = struct.pack("!BBHHH", ICMP_ECHO_REQUEST, 0, chk, pid, 1)
    packet = header + payload

    start = time.time()
    sock.sendto(packet, (dest_addr, 1))
    sock.recvfrom(1024)
    end = time.time()

    print(f"Reply from {dest_addr}: time={(end-start)*1000:.2f} ms")

host = input("Anna ip:")
ping(host)
