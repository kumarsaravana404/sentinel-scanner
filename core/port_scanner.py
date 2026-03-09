import socket
from concurrent.futures import ThreadPoolExecutor

def scan_port(target, port):

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        if s.connect_ex((target, port)) == 0:
            print(f"Open port: {port}")
            return port

        s.close()

    except:
        pass


def scan_ports(target):

    open_ports = []

    ports = range(1,1025)

    with ThreadPoolExecutor(max_workers=100) as executor:

        results = executor.map(lambda p: scan_port(target, p), ports)

    for r in results:
        if r:
            open_ports.append(r)

    return open_ports
