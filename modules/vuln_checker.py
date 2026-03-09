def check_vulnerabilities(open_ports):

    issues = []

    if 21 in open_ports:
        issues.append("FTP open - insecure")

    if 23 in open_ports:
        issues.append("Telnet open - insecure")

    if 445 in open_ports:
        issues.append("SMB exposed")

    return issues
