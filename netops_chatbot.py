
# ==========================================
# NETOPS AI - RELIABLE NETWORK ASSISTANT
# STEP 18
# ==========================================

import chromadb
from sentence_transformers import SentenceTransformer
import urllib.request
import json
import csv
import os

print("========================================")
print("             NETOPS AI")
print("      RELIABLE NETWORK ASSISTANT")
print("========================================")

# STEP 1: LOAD EMBEDDING MODEL

print("\nLoading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# STEP 2: CONNECT TO CHROMADB

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection(name="network_knowledge")

print("Knowledge database connected!")

# STEP 3: LOAD NETWORK LOGS

LOG_FILE = "sample_logs/network_logs.csv"
network_logs = []

if os.path.exists(LOG_FILE):

    with open(LOG_FILE, "r", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        for row in reader:
            network_logs.append(row)

    print("Network logs loaded:", len(network_logs))

else:
    print("Network log file not found!")


# STEP 4: CALCULATE STATISTICS

def get_network_statistics():

    stats = {
        "total_logs": len(network_logs),
        "dns_errors": 0,
        "firewall_blocks": 0,
        "connection_timeouts": 0,
        "gateway_errors": 0,
        "normal_events": 0
    }

    for log in network_logs:

        message = log.get("message", "").lower()

        if "dns resolution failed" in message:
            stats["dns_errors"] += 1

        elif "firewall blocked" in message:
            stats["firewall_blocks"] += 1

        elif "connection timeout" in message:
            stats["connection_timeouts"] += 1

        elif "gateway unreachable" in message:
            stats["gateway_errors"] += 1

        elif (
            "successfully" in message
            or "normally" in message
            or "established" in message
        ):
            stats["normal_events"] += 1

    stats["total_errors"] = (
        stats["dns_errors"]
        + stats["firewall_blocks"]
        + stats["connection_timeouts"]
        + stats["gateway_errors"]
    )

    if stats["total_errors"] >= 6:
        stats["health_status"] = "HIGH NUMBER OF ISSUES"

    elif stats["total_errors"] >= 3:
        stats["health_status"] = "MODERATE ISSUES"

    elif stats["total_errors"] > 0:
        stats["health_status"] = "LOW NUMBER OF ISSUES"

    else:
        stats["health_status"] = "NO MATCHING ISSUES DETECTED"

    return stats


# STEP 5: SEARCH NETWORK LOGS

def search_network_logs(question):

    q = question.lower()

    overall_keywords = [
        "overall", "health", "statistics",
        "summary", "all logs", "total logs"
    ]

    if any(word in q for word in overall_keywords):
        return network_logs

    categories = {
        "dns": ["dns", "domain name", "name resolution"],
        "firewall": ["firewall", "blocked", "blocking"],
        "timeout": ["timeout", "timed out"],
        "gateway": ["gateway", "router unreachable"]
    }

    selected_categories = []

    for category, keywords in categories.items():

        if any(word in q for word in keywords):
            selected_categories.append(category)

    matching_logs = []

    for log in network_logs:

        message = log.get("message", "").lower()

        for category in selected_categories:

            if category == "dns" and "dns" in message:
                matching_logs.append(log)
                break

            elif category == "firewall" and "firewall blocked" in message:
                matching_logs.append(log)
                break

            elif category == "timeout" and "connection timeout" in message:
                matching_logs.append(log)
                break

            elif category == "gateway" and "gateway unreachable" in message:
                matching_logs.append(log)
                break

    return matching_logs


# STEP 6: FORMAT LOGS

def format_logs(logs):

    if not logs:
        return "No matching logs found."

    return "\n".join(
        f"{log.get('timestamp')} | {log.get('message')}"
        for log in logs
    )


# STEP 7: GENERATE AI EXPLANATION

def generate_answer(question, knowledge, logs):

    prompt = f"""
You are NetOps AI, an assistant for network engineers.

Answer using the supplied information.

Rules:
1. Use simple English.
2. Do not invent network events.
3. Explain possible causes.
4. Give practical troubleshooting steps.
5. Do not calculate or change network statistics.
6. If information is insufficient, say so.

NETWORK KNOWLEDGE:
{knowledge}

MATCHING NETWORK LOGS:
{logs}

ENGINEER QUESTION:
{question}

Give a clear and useful answer:
"""

    data = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    }

    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(request, timeout=120) as response:

        result = json.loads(
            response.read().decode("utf-8")
        )

    return result["response"]


# STEP 8: DISPLAY PYTHON STATISTICS

def display_statistics(stats):

    print("\n========== NETWORK STATISTICS ==========")

    print("Total Logs:", stats["total_logs"])
    print("DNS Errors:", stats["dns_errors"])
    print("Firewall Blocks:", stats["firewall_blocks"])
    print("Connection Timeouts:", stats["connection_timeouts"])
    print("Gateway Errors:", stats["gateway_errors"])
    print("Normal Events:", stats["normal_events"])
    print("Total Errors:", stats["total_errors"])

    print("----------------------------------------")
    print("Network Health:", stats["health_status"])
    print("========================================")


# STEP 9: START CHATBOT

print("\nNetOps AI is ready!")
print("Type 'exit' to stop.")

SIMILARITY_THRESHOLD = 0.35

while True:

    question = input("\nEngineer: ").strip()

    if not question:
        print("Please enter a question.")
        continue

    if question.lower() in ["exit", "quit", "bye"]:
        print("NetOps AI: Goodbye!")
        break

    print("\nNetOps AI: Thinking...")

    try:

        # Search knowledge base

        embedding = model.encode(question).tolist()

        results = collection.query(
            query_embeddings=[embedding],
            n_results=3,
            include=["documents", "distances"]
        )

        documents = results["documents"][0]
        distances = results["distances"][0]

        relevant_documents = []

        for document, distance in zip(documents, distances):

            similarity = 1 - distance

            if similarity >= SIMILARITY_THRESHOLD:
                relevant_documents.append(document)

        knowledge_context = "\n\n".join(relevant_documents)

        # Search logs

        matching_logs = search_network_logs(question)
        log_context = format_logs(matching_logs)

        # Calculate statistics using Python

        statistics = get_network_statistics()

        if not relevant_documents and not matching_logs:

            print("\nNetOps AI: No relevant network information found.")
            continue

        # Generate explanation

        answer = generate_answer(
            question,
            knowledge_context,
            log_context
        )

        print("\n========================================")
        print("             AI RESPONSE")
        print("========================================")

        print(answer)

        # Display exact statistics separately

        display_statistics(statistics)

        print("\n========== SEARCH SUMMARY =============")

        print("Knowledge sections found:", len(relevant_documents))
        print("Matching network logs found:", len(matching_logs))

        print("========================================")

    except Exception as error:

        print("\nNetOps AI: Something went wrong.")
        print("Error:", error)
