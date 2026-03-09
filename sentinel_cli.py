import argparse

from utils.banner import show_banner
from utils.target_resolver import resolve_target
from core.port_scanner import scan_ports
from core.banner_grabber import grab_banner
from ai.anomaly_detector import detect_anomalies
from intelligence.threat_intel import check_ip_reputation
from recon.subdomain_finder import find_subdomains


def scan_target(target):

    ip = resolve_target(target)

    if not ip:
        print("Failed to resolve target")
        return

    print(f"\nTarget IP: {ip}")

    check_ip_reputation(ip)

    ports = scan_ports(ip)

    print("\nOpen Ports:")

    for port in ports:
        banner = grab_banner(ip, port)
        print(f"{port} -> {banner}")

    detect_anomalies(ports)

    print("\nScan Summary")
    print("-------------")
    print(f"Target: {target}")
    print(f"IP Address: {ip}")
    print(f"Open Ports Found: {len(ports)}")


def intel_target(target):

    ip = resolve_target(target)

    if not ip:
        print("Failed to resolve target")
        return

    check_ip_reputation(ip)


def recon_target(target):

    find_subdomains(target)


def main():

    show_banner()

    parser = argparse.ArgumentParser(
        description="SentinelAI - AI Powered Security Scanner"
    )

    parser.add_argument("command", help="scan | intel | recon")
    parser.add_argument("target", help="IP address or domain")

    args = parser.parse_args()

    if args.command == "scan":
        scan_target(args.target)

    elif args.command == "intel":
        intel_target(args.target)

    elif args.command == "recon":
        recon_target(args.target)

    else:
        print("Unknown command")
        print("Available commands: scan, intel, recon")


if __name__ == "__main__":
    main()
