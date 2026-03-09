from sklearn.ensemble import IsolationForest
import numpy as np

def detect_anomalies(open_ports):

    print("\nAI Threat Detection")

    if not open_ports:
        print("No ports detected")
        return

    common_ports = [22, 80, 443]

    suspicious = False

    for port in open_ports:

        if port not in common_ports:
            print(f"⚠ Unusual open port detected: {port}")
            suspicious = True

    if not suspicious:
        print("No suspicious ports detected")
