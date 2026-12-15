
# ==========================================
# NETOPS AI - NETWORK MONITOR
# STEP 15
# ==========================================

import csv
import os
from collections import Counter

print("========================================")
print("             NETOPS AI")
print("          NETWORK MONITOR")
print("========================================")

# Step 1: Load network log file

FILE_PATH = "sample_logs/network_logs.csv"

logs = []

if not os.path.exists(FILE_PATH):

    print("\nError: Network log file not found!")
    exit()

with open(FILE_PATH, "r", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    for row in reader:
        logs.append(row)

print("\nNetwork logs loaded successfully!")

# Step 2: Count total logs

total_logs = len(logs)

# Step 3: Count network problems

dns_errors = 0
firewall_blocks = 0
connection_timeouts = 0
gateway_errors = 0

severity_count = Counter()

for log in logs:

    message = log.get("message", "").lower()

    severity = log.get("severity", "").strip().upper()

    if "dns" in message:
        dns_errors += 1

    if "firewall" in message or "blocked" in message:
        firewall_blocks += 1

    if "timeout" in message:
        connection_timeouts += 1

    if "gateway" in message:
        gateway_errors += 1

    if severity:
        severity_count[severity] += 1

# Step 4: Display network statistics

print("\n========================================")
print("       NETWORK HEALTH REPORT")
print("========================================")

print("\nTotal Network Logs:", total_logs)

print("\nNetwork Problems:")

print("DNS Errors:", dns_errors)

print("Firewall Blocks:", firewall_blocks)

print("Connection Timeouts:", connection_timeouts)

print("Gateway Errors:", gateway_errors)

# Step 5: Display severity statistics

print("\nSeverity Statistics:")

for severity, count in severity_count.items():

    print(severity, ":", count)

# Step 6: Generate network health summary

total_errors = (
    dns_errors
    + firewall_blocks
    + connection_timeouts
    + gateway_errors
)

print("\n========================================")
print("       NETWORK HEALTH SUMMARY")
print("========================================")

if total_logs == 0:

    print("No network logs available.")

elif total_errors == 0:

    print("No matching network problems detected.")

elif total_errors <= 2:

    print("Network condition: LOW NUMBER OF ISSUES")

elif total_errors <= 5:

    print("Network condition: MODERATE ISSUES")

else:

    print("Network condition: HIGH NUMBER OF ISSUES")

print("\nTotal matching problem counts:", total_errors)

print("========================================")
print("       MONITORING COMPLETED")
print("========================================")
