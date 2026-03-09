from modules.risk_score import calculate_risk
from advisor.security_advisor import security_advice
from intelligence.threat_intel import check_ip_reputation
from ai.anomaly_detector import detect_anomalies
from utils.target_resolver import resolve_target
from core.port_scanner import scan_ports
from core.banner_grabber import grab_banner
from core.os_detector import detect_os
from modules.vuln_checker import check_vulnerabilities


target = input("Enter IP or domain: ")

ip = resolve_target(target)

if not ip:
    print("Invalid target")
    exit()

print(f"Target IP: {ip}")

check_ip_reputation(ip)

ports = scan_ports(ip)

print("\nOpen Ports:")

for port in ports:
    banner = grab_banner(ip, port)
    print(f"{port} -> {banner}")

detect_anomalies(ports)

os_name = detect_os(ip)

print("\nPossible OS:", os_name)

vulns = check_vulnerabilities(ports)

if vulns:

    print("\nSecurity Issues:")

    for v in vulns:
        print("-", v)
