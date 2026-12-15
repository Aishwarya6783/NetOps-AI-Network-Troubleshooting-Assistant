
# ==========================================
# NETOPS AI - CSV NETWORK LOG ANALYZER
# STEP 5
# ==========================================

import csv

print("====================================")
print("           NETOPS AI")
print("       CSV LOG ANALYZER")
print("====================================")

# Step 1: Open CSV file

file_path = "sample_logs/network_logs.csv"

try:

    with open(file_path, "r") as file:

        reader = csv.DictReader(file)

        logs = list(reader)

    print("\nCSV file read successfully!")

    # Step 2: Initialize counters

    dns_count = 0
    firewall_count = 0
    timeout_count = 0
    gateway_count = 0

    critical_count = 0
    high_count = 0
    medium_count = 0

    # Step 3: Analyze CSV records

    print("\n========== ANALYZING LOGS ==========\n")

    for log in logs:

        timestamp = log["timestamp"]
        message = log["message"]

        print("Time:", timestamp)

        if "DNS resolution failed" in message:

            dns_count += 1
            medium_count += 1

            print("Severity: MEDIUM")
            print("Problem: DNS failure")
            print("Action: Check DNS configuration.")

        elif "Firewall blocked" in message:

            firewall_count += 1
            high_count += 1

            print("Severity: HIGH")
            print("Problem: Firewall blocking traffic")
            print("Action: Review firewall rules.")

        elif "Connection timeout" in message:

            timeout_count += 1
            high_count += 1

            print("Severity: HIGH")
            print("Problem: Connection timeout")
            print("Action: Check server connectivity.")

        elif "Gateway unreachable" in message:

            gateway_count += 1
            critical_count += 1

            print("Severity: CRITICAL")
            print("Problem: Gateway unreachable")
            print("Action: Check gateway and routing.")

        else:

            print("Status: Normal")

        print("------------------------------------")

    # Step 4: Generate report

    total_errors = (
        dns_count +
        firewall_count +
        timeout_count +
        gateway_count
    )

    print("\n========== FINAL REPORT ==========")

    print("DNS Errors:", dns_count)
    print("Firewall Errors:", firewall_count)
    print("Connection Timeouts:", timeout_count)
    print("Gateway Errors:", gateway_count)

    print("\n========== SEVERITY REPORT ==========")

    print("Critical Issues:", critical_count)
    print("High Issues:", high_count)
    print("Medium Issues:", medium_count)

    print("\nTotal Issues:", total_errors)
    print("Total Records:", len(logs))

    print("\nCSV analysis completed!")

except FileNotFoundError:

    print("\nERROR: CSV file not found!")

except KeyError:

    print("\nERROR: CSV columns are incorrect!")

    print("Required columns: timestamp, message")
