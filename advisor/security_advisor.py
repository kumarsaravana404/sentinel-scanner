def security_advice(open_ports):

    print("\nSecurity Advisor")

    if 22 in open_ports:
        print("SSH detected:")
        print(" → Disable root login")
        print(" → Use SSH key authentication")

    if 80 in open_ports:
        print("HTTP detected:")
        print(" → Redirect traffic to HTTPS")

    if 443 in open_ports:
        print("HTTPS detected:")
        print(" → Ensure TLS configuration is secure")

    if not open_ports:
        print("No services detected")
