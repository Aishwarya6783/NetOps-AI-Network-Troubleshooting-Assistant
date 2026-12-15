
import json
import urllib.request
import urllib.error

print("=" * 45)
print("          NETOPS AI")
print("       OLLAMA CONNECTION")
print("=" * 45)

url = "http://localhost:11434/api/generate"

prompt = input("\nEngineer: Ask your network question: ")

data = {
    "model": "llama3.2:3b",
    "prompt": prompt,
    "stream": False
}

try:
    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    response = urllib.request.urlopen(request)

    result = json.loads(response.read().decode("utf-8"))

    print("\n" + "=" * 45)
    print("          AI RESPONSE")
    print("=" * 45)

    print(result["response"])

    print("\n" + "=" * 45)
    print("       RESPONSE COMPLETED")
    print("=" * 45)

except urllib.error.URLError:
    print("\nERROR: Cannot connect to Ollama.")
    print("Make sure Ollama is running.")

except Exception as error:
    print("\nERROR:", error)
