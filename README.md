# 🤖 AI-Smart-Customer-Support-Agent  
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

<img width="1150" height="1095" alt="image" src="https://github.com/user-attachments/assets/0288114b-455f-4285-9a77-8cd46edd90bb" />
<img width="1099" height="421" alt="image" src="https://github.com/user-attachments/assets/79b63858-9dad-441c-bb89-e3f8717768c7" />
<img width="752" height="423" alt="image" src="https://github.com/user-attachments/assets/697b716f-83df-46cf-9839-50574c983529" />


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
```

---

## 🧠 Core Design Principles

- Modular Agent-Based Architecture  
- Separation of Concerns  
- Vector-Based Context Retrieval  
- Local Model Deployment  
- Scalable Orchestration Logic  
- Extensible for APIs & Web Integration  

---

## 🛠️ Tech Stack

### Programming
- Python 3.x

### AI / ML
- Sentence Transformers (`all-MiniLM-L6-v2`)
- Local Embedding Models
- LLM-based Response Generation
- Multi-Agent Orchestration

### Data & Storage
- ChromaDB (Vector Database)
- Pandas
- Excel Processing

### Engineering
- Virtual Environments
- Modular Codebase Design
- Git Version Control

---

## 📂 Project Structure

```
AI-Smart-Customer-Support-Agent/
│
├── agents/                         
├── chroma_db/                      
├── data/                           
├── local_models/all-MiniLM-L6-v2   
├── gen_model.py                    
├── main_agent2.py                  
├── requirements.txt                
├── routed_tickets.xlsx             
└── README.md
```

---

## ⚙️ How It Works

### 1️⃣ Ticket Ingestion  
Tickets are loaded from structured data sources.

### 2️⃣ Semantic Embedding  
Text is converted into dense vector representations using `all-MiniLM-L6-v2`.

### 3️⃣ Context Retrieval  
ChromaDB performs similarity search for contextual grounding.

### 4️⃣ Agent Orchestration  
- Intent Agent detects category  
- Routing Agent assigns queue  
- Response Agent generates contextual reply  

### 5️⃣ Structured Output  
Processed tickets are exported to `routed_tickets.xlsx`.

---

## ▶️ Running the Project

### 1️⃣ Clone Repository

```bash
git clone https://github.com/SathyaSwaroop007/AI-Smart-Support-Agent.git
cd AI-Smart-Support-Agent
```

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate:

**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the System

```bash
python main_agent2.py
```



Sathya Swaroop AI Systems | Multi-Agent Architectures | LLM Applications
