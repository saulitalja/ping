import subprocess

ip = input("IP address: ")
subprocess.run(["ping", "-n", "4", ip])
