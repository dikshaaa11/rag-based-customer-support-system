# AI-Powered Customer Support Automation System

## Overview

This project is an AI-powered Customer Support Automation System built using **LangGraph**, **LangChain**, **Ollama**, **ChromaDB**, and **SQLite**.

The system automates customer support by classifying customer queries, routing them to specialized support agents, retrieving relevant company information using Retrieval-Augmented Generation (RAG), maintaining customer conversation history, and performing human approval for high-risk requests.

Unlike traditional customer support systems, this project demonstrates an agentic workflow where multiple AI agents collaborate to solve customer problems.

---

# Features

* Intent Classification
* Multi-Agent Routing using LangGraph
* Sales Support Agent
* Technical Support Agent
* Billing Support Agent
* Account Support Agent
* Retrieval-Augmented Generation (RAG)
* Chroma Vector Database
* Ollama Local LLM
* SQLite Conversation Memory
* Human-in-the-Loop Approval
* Supervisor Agent
* Final Response Generation

---

# Technologies Used

* Python
* LangGraph
* LangChain
* Ollama
* ChromaDB
* SQLite
* Nomic Embed Text Embeddings

---

# Project Structure

```
customer-support-system/
│
├── agents/
│   ├── sales.py
│   ├── billing.py
│   ├── technical.py
│   └── account.py
│
├── graph/
│   ├── graph.py
│   ├── nodes.py
│   ├── routing.py
│   └── state.py
│
├── knowledge_base/
│   ├── company_policy.txt
│   ├── pricing_guide.txt
│   ├── technical_manual.txt
│   └── faq.txt
│
├── memory/
│   ├── sqlite_memory.py
│   └── memory.db
│
├── rag/
│   ├── ingest.py
│   └── retriever.py
│
├── chroma_db/
│
├── main.py
├── llm.py
├── pyproject.toml
├── README.md
└── .env
```

---

# Workflow

```
Customer Query
       │
       ▼
Intent Classification
       │
       ▼
Conditional Routing
       │
       ├──────────────► Sales Agent
       │
       ├──────────────► Technical Agent
       │
       ├──────────────► Billing Agent
       │
       ├──────────────► Account Agent
       │
       └──────────────► Memory Node
                           │
                           ▼
                    SQLite Memory
```

For Sales, Technical, Billing and Account queries:

```
Intent Classification
        │
        ▼
Document Retrieval (RAG)
        │
        ▼
Support Agent
        │
        ▼
Approval Check
        │
        ├────────► Human Approval
        │
        ▼
Supervisor
        │
        ▼
Save Memory
        │
        ▼
Final Response
```

---

# Knowledge Base

The system retrieves information from four company documents.

* Company Policy
* Pricing Guide
* Technical Manual
* Frequently Asked Questions (FAQ)

These documents are embedded using **nomic-embed-text** and stored inside **ChromaDB**.

---

# Memory

Conversation history is stored using SQLite.

Each interaction stores

* Customer Name
* Department
* Customer Query
* AI Response

The Memory Node retrieves previous customer issues when requested.

Example:

Customer:

```
My name is David.
I have a billing issue.
```

Later:

```
What was my previous support issue?
```

The system retrieves the previous interaction from SQLite.

---

# Human-in-the-Loop

The following requests require manual approval.

* Refund Requests
* Subscription Cancellation
* Account Closure
* Compensation Requests
* Escalation to Management

If approval is required, the workflow pauses until the supervisor approves or rejects the request.

---

# Supervisor Agent

The Supervisor Agent validates the generated response.

If approval is required:

* Approved → Final response sent.
* Rejected → Customer informed that the request cannot be processed.

Otherwise, the Supervisor forwards the generated response directly.

---

# State Variables

The LangGraph state contains

* customer_name
* customer_id
* query
* intent
* department
* context
* retrieved_docs
* conversation_history
* approval_required
* approved
* response
* final_response

---

# Installation

Clone the repository

```bash
git clone <repository-url>
cd customer-support-system
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
uv sync
```

or

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Install Ollama

https://ollama.com

Pull the required models

```bash
ollama pull llama3.2
```

```bash
ollama pull nomic-embed-text
```

Verify installation

```bash
ollama list
```

---

# Create Vector Database

Run

```bash
python rag/ingest.py
```

This creates the Chroma vector database from the knowledge base documents.

---

# Run the Project

```bash
python main.py
```

---

# Sample Queries

### Query 1

```
What are your pricing plans?
```

Expected Department

```
Sales
```

---

### Query 2

```
I forgot my password.
```

Expected Department

```
Account
```

---

### Query 3

```
My application crashes whenever I upload a file.
```

Expected Department

```
Technical Support
```

---

### Query 4

```
I need a refund.
```

Expected Department

```
Billing
```

Human approval required.

---

### Query 5

```
What was my previous support issue?
```

Expected Department

```
Memory
```

SQLite retrieves the previous conversation.

---

# Future Improvements

* Web Interface using Streamlit
* Authentication
* Multiple User Sessions
* Semantic Memory
* Hybrid Search
* PDF Knowledge Base Support
* Human Dashboard
* Email Notifications
* Persistent Chat History
* Conversation Analytics

---

# Deliverables

* LangGraph Workflow
* Multi-Agent Customer Support System
* Retrieval-Augmented Generation
* SQLite Memory
* Human Approval Workflow
* Supervisor Agent
* Local LLM using Ollama
* Chroma Vector Database

---

# Author

**Diksha Sengupta**

Computer Science Engineering

VIT Bhopal University
