
# ==========================================
# NETOPS AI - TEXT EMBEDDINGS
# STEP 8
# ==========================================

from sentence_transformers import SentenceTransformer, util
import re

print("========================================")
print("             NETOPS AI")
print("       SEMANTIC SEARCH SYSTEM")
print("========================================")

# Step 1: Load the knowledge base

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

    sections = [
        section.strip()
        for section in sections
        if section.strip()
    ]

    print("Total knowledge sections:", len(sections))

    # Step 3: Load embedding model

    print("\nLoading embedding model...")

    model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    print("Embedding model loaded successfully!")

    # Step 4: Convert knowledge into embeddings

    print("\nCreating document embeddings...")

    document_embeddings = model.encode(
        sections,
        convert_to_tensor=True
    )

    print("Document embeddings created!")

    # Step 5: Get engineer question

    question = input(
        "\nEngineer: Enter your network problem: "
    )

    # Step 6: Convert question into embedding

    question_embedding = model.encode(
        question,
        convert_to_tensor=True
    )

    # Step 7: Calculate similarity

    similarity_scores = util.cos_sim(
        question_embedding,
        document_embeddings
    )[0]

    # Step 8: Find the best matching sections

    top_results = similarity_scores.topk(
        k=min(3, len(sections))
    )

    # Step 9: Display results

    print("\n========================================")
    print("       SEMANTIC SEARCH RESULTS")
    print("========================================")

    for rank, (index, score) in enumerate(
        zip(top_results.indices, top_results.values),
        start=1
    ):

        print(f"\nResult {rank}")

        print("Similarity Score:",
              round(score.item(), 4))

        print("----------------------------------------")

        print(sections[index.item()])

    print("\n========================================")
    print("       SEARCH COMPLETED")
    print("========================================")

except FileNotFoundError:

    print("\nERROR: Knowledge base file not found!")

except Exception as error:

    print("\nAn error occurred:", error)
