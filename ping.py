import socket
import time
import sys

if len(sys.argv) != 2:
    print(f"Usage: python {sys.argv[0]} <ip-address>")
    sys.exit(1)

host = sys.argv[1]

start = time.time()
try:
    sock = socket.create_connection((host, 443), timeout=1)
    rtt = (time.time() - start) * 1000
    print(f"Reply from {host}: time={int(rtt)} ms")
    sock.close()
except:
    print(f"Request to {host} timed out")
