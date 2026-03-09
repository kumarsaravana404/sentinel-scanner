import socket
import ssl

def grab_banner(ip, port):
    """
    Attempts to grab a service banner from an open port.

    Args:
        ip (str): Target IP address
        port (int): Open port number

    Returns:
        str: Detected service banner or service name
    """

    # Quick detection for HTTPS
    if port == 443:
        return "HTTPS Service"

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)

        s.connect((ip, port))

        # If HTTP, send a HEAD request
        if port == 80:
            request = f"HEAD / HTTP/1.1\r\nHost: {ip}\r\n\r\n"
            s.send(request.encode())

        banner = s.recv(1024)

        s.close()

        if banner:
            banner_text = banner.decode(errors="ignore")
            return banner_text.split("\n")[0]

        return "Service detected"

    except socket.timeout:
        return "No response"

    except socket.error:
        return "Unknown service"
