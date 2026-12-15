
# ==========================================
# NETOPS AI - KNOWLEDGE RETRIEVAL SYSTEM
# STEP 7
# ==========================================

import re

print("========================================")
print("              NETOPS AI")
print("       KNOWLEDGE RETRIEVAL SYSTEM")
print("========================================")

# Step 1: Load knowledge base

file_path = "knowledge_base/network_troubleshooting.txt"

try:

    with open(file_path, "r", encoding="utf-8") as file:
        knowledge = file.read()

    print("\nKnowledge base loaded successfully!")

    # Step 2: Divide knowledge into sections

    sections = re.split(
        r"(?m)^\s*\d+\.\s+",
        knowledge
    )

    # Remove empty sections

    sections = [s.strip() for s in sections if s.strip()]

    # Step 3: Get engineer's question

    question = input(
        "\nEngineer: What is your network problem? "
    )

    # Step 4: Clean the question

    stop_words = {
        "the", "is", "a", "an", "to", "my",
        "why", "what", "how", "can", "do",
        "does", "i", "am", "unable", "and",
        "of", "in", "on", "for", "with",
        "me", "it", "be", "are"
    }

    question_words = re.findall(
        r"\b[a-zA-Z]+\b",
        question.lower()
    )

    keywords = [
        word for word in question_words
        if word not in stop_words
    ]

    # Step 5: Search knowledge base

    results = []

    for section in sections:

        section_lower = section.lower()

        score = 0

        for word in keywords:

            if re.search(
                r"\b" + re.escape(word) + r"\b",
                section_lower
            ):
                score += 1

        if score > 0:
            results.append((score, section))

    # Step 6: Sort relevant results

    results.sort(
        key=lambda item: item[0],
        reverse=True
    )

    # Step 7: Display retrieved information

    print("\n========================================")
    print("       RETRIEVED KNOWLEDGE")
    print("========================================")

    if results:

        for index, (score, section) in enumerate(
            results[:3], start=1
        ):

            print(f"\nResult {index}")
            print("Matching keywords:", score)
            print("----------------------------------------")
            print(section)

    else:

        print("\nNo matching information found.")

        print("Try asking about DNS, firewall,")
        print("gateway, timeout or internet connectivity.")

    print("\n========================================")
    print("       SEARCH COMPLETED")
    print("========================================")

except FileNotFoundError:

    print("\nERROR: Knowledge base file not found!")

    print("Check the knowledge_base folder.")

