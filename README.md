# 🤖 AI-Smart-Support-Agent  
**AI-Driven Multi-Agent Customer Support Automation System**

A production-style multi-agent architecture that automates customer support ticket classification, routing, and response generation using semantic embeddings and vector search.

Built to simulate real-world enterprise support systems with modular AI agent orchestration and scalable design principles.

---

## 🚀 Problem Statement

Enterprise customer support teams handle thousands of tickets daily. Manual triage leads to:

- Slow response times  
- Incorrect routing  
- Increased operational cost  
- Inconsistent resolution quality  

This system demonstrates how AI agents + vector search can automate and optimize the entire support pipeline.

---

# 🏗️ System Architecture

## 🔄 High-Level Flow

```mermaid
flowchart TD
    A[Customer Tickets - Excel/Data] --> B[Text Preprocessing]
    B --> C[Embedding Model - all-MiniLM-L6-v2]
    C --> D[ChromaDB - Vector Store]
    D --> E[Multi-Agent Orchestrator]
    E --> F1[Intent Classification Agent]
    E --> F2[Routing Agent]
    E --> F3[Response Generation Agent]
    F1 --> G[Structured Output - routed_tickets.xlsx]
    F2 --> G
    F3 --> G

🧠 Core Design Principles

Modular Agent-Based Architecture

Separation of Concerns

Vector-Based Context Retrieval

Local Model Deployment

Scalable Orchestration Logic

Extensible for APIs & Web Integration

🛠️ Tech Stack
Programming

Python 3.x

AI / ML

Sentence Transformers (all-MiniLM-L6-v2)

Local Embedding Models

LLM-based Response Generation

Multi-Agent Orchestration

Data & Storage

ChromaDB (Vector Database)

Pandas

Excel Processing

Engineering

Virtual Environments

Modular Codebase Design

Git Version Control

📂 Project Structure
AI-Smart-Support-Agent/
│
├── agents/                         # Multi-agent logic modules
├── chroma_db/                      # Vector database storage
├── data/                           # Input data files
├── local_models/all-MiniLM-L6-v2   # Local embedding model
├── gen_model.py                    # Model generation logic
├── main_agent2.py                  # Main execution file
├── requirements.txt                # Dependencies
├── routed_tickets.xlsx             # Processed ticket output
└── README.md

⚙️ How It Works
1️⃣ Ticket Ingestion

Tickets are loaded from structured data sources.

2️⃣ Semantic Embedding

Text is converted into dense vector representations using all-MiniLM-L6-v2.

3️⃣ Context Retrieval

ChromaDB performs similarity search for contextual grounding.

4️⃣ Agent Orchestration

Intent Agent detects category

Routing Agent assigns queue

Response Agent generates contextual reply

5️⃣ Structured Output

Processed tickets are exported to routed_tickets.xlsx.

▶️ Running the Project
1️⃣ Clone Repository

git clone https://github.com/SathyaSwaroop007/AI-Smart-Support-Agent.git
cd AI-Smart-Support-Agent

2️⃣ Create Virtual Environment (Recommended)
python -m venv venv

Activate:

Windows

venv\Scripts\activate

Mac/Linux

source venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Run the System
python main_agent2.py