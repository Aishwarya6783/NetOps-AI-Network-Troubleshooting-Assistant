
# ==========================================
# NETOPS AI - CHROMADB VECTOR DATABASE
# STEP 9
# ==========================================

import chromadb
from sentence_transformers import SentenceTransformer
import re

print("========================================")
print("             NETOPS AI")
print("        CHROMADB VECTOR DATABASE")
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

    sections = [
        section.strip()
        for section in sections
        if section.strip()
    ]

    print("Total sections:", len(sections))

    # Step 3: Load embedding model

    print("\nLoading embedding model...")

    model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    print("Embedding model loaded!")

    # Step 4: Create document embeddings

    print("\nCreating embeddings...")

    embeddings = model.encode(
        sections,
        convert_to_numpy=True
    )

    print("Embeddings created successfully!")

    # Step 5: Create persistent ChromaDB database

    print("\nConnecting to ChromaDB...")

    client = chromadb.PersistentClient(
        path="chroma_db"
    )

    collection = client.get_or_create_collection(
        name="network_knowledge",
        metadata={"hnsw:space": "cosine"}
    )

    print("ChromaDB connected!")

    # Step 6: Store documents and embeddings

    ids = [
        f"network_section_{i}"
        for i in range(len(sections))
    ]

    collection.upsert(
        ids=ids,
        documents=sections,
        embeddings=embeddings.tolist()
    )

    print("\nDocuments stored in ChromaDB!")

    print(
        "Total stored documents:",
        collection.count()
    )

    # Step 7: Ask engineer a question

    question = input(
        "\nEngineer: Enter your network problem: "
    )

    # Step 8: Convert question into embedding

    question_embedding = model.encode(
        question,
        convert_to_numpy=True
    )

    # Step 9: Search ChromaDB

    results = collection.query(
        query_embeddings=[
            question_embedding.tolist()
        ],
        n_results=min(3, collection.count())
    )

    # Step 10: Display retrieved results

    print("\n========================================")
    print("       CHROMADB SEARCH RESULTS")
    print("========================================")

    documents = results["documents"][0]
    distances = results["distances"][0]

    for index, (document, distance) in enumerate(
        zip(documents, distances),
        start=1
    ):

        similarity = 1 - distance

        print(f"\nResult {index}")

        print(
            "Similarity Score:",
            round(similarity, 4)
        )

        print("----------------------------------------")

        print(document)

    print("\n========================================")
    print("       DATABASE SEARCH COMPLETED")
    print("========================================")

except FileNotFoundError:

    print("\nERROR: Knowledge base file not found!")

except Exception as error:

    print("\nERROR:", error)
