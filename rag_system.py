
# ==========================================
# NETOPS AI - RAG SYSTEM
# STEP 11
# ==========================================

import chromadb
from sentence_transformers import SentenceTransformer
import urllib.request
import json

print("=" * 45)
print("              NETOPS AI")
print("       RAG TROUBLESHOOTING SYSTEM")
print("=" * 45)


try:

    # STEP 1: Load embedding model

    print("\nLoading embedding model...")

    model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    print("Embedding model loaded successfully!")


    # STEP 2: Connect to ChromaDB

    print("\nConnecting to ChromaDB...")

    client = chromadb.PersistentClient(
        path="chroma_db"
    )

    collection = client.get_collection(
        name="network_knowledge"
    )

    print("ChromaDB connected successfully!")

    print(
        "Knowledge documents:",
        collection.count()
    )


    # STEP 3: Ask engineer a question

    question = input(
        "\nEngineer: Enter your network problem: "
    )


    # STEP 4: Convert question into embedding

    print("\nSearching relevant knowledge...")

    question_embedding = model.encode(
        question,
        convert_to_numpy=True
    )


    # STEP 5: Retrieve relevant documents

    results = collection.query(
        query_embeddings=[
            question_embedding.tolist()
        ],
        n_results=min(3, collection.count())
    )

    documents = results["documents"][0]
    distances = results["distances"][0]


    # STEP 6: Prepare retrieved knowledge

    context = ""

    print("\n========================================")
    print("       RETRIEVED KNOWLEDGE")
    print("========================================")

    for index, (document, distance) in enumerate(
        zip(documents, distances),
        start=1
    ):

        similarity = 1 - distance

        print(f"\nResult {index}")
        print("Similarity:", round(similarity, 4))
        print("----------------------------------------")
        print(document)

        context += "\n" + document + "\n"


    # STEP 7: Prepare RAG prompt

    prompt = f"""
You are NetOps AI, an expert network
troubleshooting assistant.

Answer the engineer's question using
the retrieved knowledge below.

ENGINEER QUESTION:
{question}

RETRIEVED NETWORK KNOWLEDGE:
{context}

INSTRUCTIONS:
1. Explain the problem in simple English.
2. Identify possible causes.
3. Provide step-by-step troubleshooting.
4. Use the retrieved knowledge as your main source.
5. Do not invent specific network logs or test results.
6. If the retrieved knowledge is insufficient,
   clearly mention what additional information is needed.

Provide a clear and professional answer.
"""


    # STEP 8: Send prompt to Ollama

    print("\n========================================")
    print("       GENERATING AI RESPONSE")
    print("========================================")

    url = "http://localhost:11434/api/generate"

    data = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={
            "Content-Type": "application/json"
        }
    )

    response = urllib.request.urlopen(
        request,
        timeout=180
    )

    result = json.loads(
        response.read().decode("utf-8")
    )


    # STEP 9: Display final AI answer

    print("\n========================================")
    print("       NETOPS AI FINAL ANSWER")
    print("========================================")

    print(result["response"])

    print("\n========================================")
    print("       RAG SEARCH COMPLETED")
    print("========================================")


except Exception as error:

    print("\nERROR:", error)

    print("\nPlease check:")
    print("1. Ollama is running.")
    print("2. Llama 3.2 model is installed.")
    print("3. ChromaDB database exists.")
    print("4. Knowledge base is available.")
