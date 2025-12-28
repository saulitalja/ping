import socket
import time
import sys

# Tarkistetaan, että IP-osoite on annettu komentorivillä
if len(sys.argv) != 2:
    print(f"Usage: python {sys.argv[0]} <ip-address>")
    sys.exit(1)

host = sys.argv[1]

start = time.time()
try:
    # TCP-yhteys porttiin 80 (HTTP), koska lähes aina auki
    sock = socket.create_connection((host, 80), timeout=1)
    rtt = (time.time() - start) * 1000  # millisekunnit
    print(f"Reply from {host}: time={int(rtt)} ms")
    sock.close()
except socket.gaierror:
    print(f"Invalid address: {host}")
except (socket.timeout, ConnectionRefusedError):
    print(f"Request to {host} timed out")
