import requests

def check_ip_reputation(ip):

    print("\nThreat Intelligence Report")

    try:
        url = f"https://ipinfo.io/{ip}/json"

        response = requests.get(url, timeout=10)

        data = response.json()

        country = data.get("country", "Unknown")
        org = data.get("org", "Unknown")
        hostname = data.get("hostname", "Unknown")

        print(f"IP Address: {ip}")
        print(f"Country: {country}")
        print(f"Organization: {org}")
        print(f"Hostname: {hostname}")

        # Risk analysis
        org_lower = org.lower()

        if "google" in org_lower:
            print("Risk Level: Trusted Infrastructure")

        elif "microsoft" in org_lower:
            print("Risk Level: Trusted Infrastructure")

        elif "amazon" in org_lower:
            print("Risk Level: Trusted Infrastructure")

        elif "facebook" in org_lower or "meta" in org_lower:
             print("Risk Level: Trusted Infrastructure")

        elif "cloud" in org_lower or "hosting" in org_lower:
            print("Risk Level: Low (Cloud Provider)")

        elif "cloud" in org_lower or "hosting" in org_lower:
            print("Risk Level: Low (Cloud Provider)")

        else:
            print("Risk Level: Unknown")

    except Exception as e:
        print("Threat intelligence lookup failed")
        print(f"Error: {e}")
