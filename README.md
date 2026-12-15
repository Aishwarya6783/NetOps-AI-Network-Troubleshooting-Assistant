# NetOps AI – AI-Powered Network Troubleshooting Assistant

An AI-powered network troubleshooting assistant that analyzes network logs, identifies common network issues, retrieves troubleshooting knowledge, and provides explanations using a locally running Large Language Model (LLM).

## Project Overview

Network engineers often need to manually inspect network logs to identify problems such as DNS failures, firewall blocks, connection timeouts, and gateway errors.

**NetOps AI** helps simplify this process by combining Python-based log analysis, Retrieval-Augmented Generation (RAG), vector search, and a local LLM.

The system provides a web dashboard where users can view network statistics, analyze errors, and ask troubleshooting questions through an AI chatbot.

## Key Features

- **Network Log Analysis:** Reads and analyzes network logs stored in CSV format.
- **RAG Implementation:** Retrieves relevant troubleshooting knowledge using ChromaDB.
- **Semantic Search:** Uses sentence embeddings to find relevant troubleshooting information.
- **AI-Powered Chatbot:** Generates troubleshooting explanations using Llama 3.2.
- **Network Statistics:** Calculates DNS errors, firewall blocks, connection timeouts, gateway errors, and normal events using Python.
- **Web Dashboard:** Displays network statistics, an error analysis chart, and recent network logs.
- **Network Connectivity Check:** Includes a Python script that checks connectivity to the configured router using ping.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development and log processing |
| Flask | Web application and API |
| ChromaDB | Vector database |
| Sentence Transformers | Text embeddings |
| RAG | Knowledge retrieval and grounded AI responses |
| Ollama | Local LLM execution |
| Llama 3.2 | AI-generated troubleshooting explanations |
| HTML, CSS, JavaScript | Dashboard interface |
| Chart.js | Network error visualization |

## System Architecture

```text
       Network Log Files (CSV)
                  |
                  v
          Python Log Analysis
                  |
          +-------+--------+
          |                |
          v                v
    Network Statistics   ChromaDB
          |             Vector Search
          |                |
          +-------+--------+
                  |
                  v
           Retrieved Context
                  |
                  v
             Ollama LLM
             Llama 3.2
                  |
                  v
          AI Troubleshooting
               Response
                  |
                  v
           Flask Web Dashboard
                  |
                  v
             User Interface
```

## Project Structure

```text
NetOps AI/
│
├── knowledge_base/
│   └── network_troubleshooting.txt
│
├── sample_logs/
│   ├── network_logs.csv
│   └── network_logs.txt
│
├── app.py
├── embeddings.py
├── chroma_database.py
├── knowledge_search.py
├── rag_system.py
├── netops_chatbot.py
├── network_monitor.py
├── ollama_test.py
├── web_app.py
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Aishwarya6783/NetOps-AI-Network-Troubleshooting-Assistant.git
```

### 2. Open the Project Folder

```bash
cd NetOps-AI-Network-Troubleshooting-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Required Libraries

```bash
pip install flask chromadb sentence-transformers
```

### 5. Install Ollama

Download Ollama from:

https://ollama.com/

Download the Llama 3.2 model:

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running locally.

### 6. Initialize the Vector Database

```bash
python chroma_database.py
```

### 7. Run the Web Application

```bash
python web_app.py
```

Open your browser:

http://127.0.0.1:5000

## Example Network Issues Analyzed

The sample dataset includes:

- DNS resolution failures
- Firewall blocked outbound traffic
- Connection timeouts
- Gateway unreachable errors
- Normal server events

## Example Questions

Users can ask the AI assistant questions such as:

- Show DNS failures.
- Why are connection timeouts happening?
- Show firewall-related problems.
- What is the overall network health?
- How can I troubleshoot gateway connectivity issues?

## Future Enhancements

- Integration with live network devices.
- Real-time network monitoring.
- SNMP and Syslog integration.
- Improved AI response accuracy through deterministic log analysis.
- Advanced network anomaly detection.
- Network monitoring dashboard enhancements.

## Project Status

**Working Prototype**

The current implementation uses sample network logs and a local LLM. The separate network monitoring script performs a basic router connectivity check. Full integration with enterprise network devices and real-time monitoring is planned for future development.

## Author

**Aishwarya Kshirsagar**

Electronics and Communication Engineering

GitHub: https://github.com/Aishwarya6783

---

If you find this project interesting, feel free to explore the repository and its implementation.