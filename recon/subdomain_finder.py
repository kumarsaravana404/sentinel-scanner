import requests

def find_subdomains(domain):

    print("\nRecon: Subdomain Discovery")

    subdomains = set()

    # Source 1: crt.sh
    try:
        url = f"https://crt.sh/?q=%25.{domain}&output=json"
        response = requests.get(url, timeout=10)

        if response.status_code == 200:

            data = response.json()

            for entry in data:
                names = entry.get("name_value", "")

                for sub in names.split("\n"):
                    if domain in sub:
                        subdomains.add(sub.strip())

    except:
        print("crt.sh lookup failed")

    # Source 2: HackerTarget
    try:
        url = f"https://api.hackertarget.com/hostsearch/?q={domain}"
        response = requests.get(url, timeout=10)

        if response.status_code == 200:

            lines = response.text.split("\n")

            for line in lines:
                if "," in line:
                    sub = line.split(",")[0]
                    subdomains.add(sub.strip())

    except:
        print("HackerTarget lookup failed")

    if not subdomains:
        print("No subdomains discovered")
        return

    print("\nSubdomains Found")
    print("----------------")

    for sub in sorted(subdomains)[:30]:
        print(sub)

    print(f"\nTotal discovered: {len(subdomains)}")
