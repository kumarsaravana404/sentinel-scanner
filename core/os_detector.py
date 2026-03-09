import subprocess

def detect_os(ip):

    try:

        result = subprocess.check_output(
            ["ping", "-c", "1", ip],
            stderr=subprocess.DEVNULL
        ).decode()

        if "ttl=64" in result.lower():
            return "Linux/Unix"

        elif "ttl=128" in result.lower():
            return "Windows"

    except:
        pass

    return "Unknown"
