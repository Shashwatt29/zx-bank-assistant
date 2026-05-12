ZX Bank Conversational AI Backend
Overview

This project is a lightweight conversational AI backend developed for ZX Bank, a digital-first banking institution.

The assistant supports:

Multi-turn conversations
Smart retrieval from banking documents
Small talk handling
Human escalation workflow
Adversarial query protection
Context-aware responses
Logging and observability

The backend is built using FastAPI and follows a modular architecture for easy scalability and maintenance.

Architecture Overview
System Flow
User Query
   ↓
Query Classifier
   ↓
 ┌────────────────────────────┐
 │ Query Type Detection       │
 │ - Small Talk               │
 │ - Banking Query            │
 │ - Human Escalation         │
 │ - Unsafe Query             │
 └────────────────────────────┘
   ↓
If Retrieval Needed?
   ↓
Hybrid Retriever (BM25 + Embeddings)
   ↓
Relevant Chunks Retrieved
   ↓
Response Generator
   ↓
Grounded Response + Citations
Tech Stack
FastAPI
Python
Sentence Transformers
BM25
FAISS
OpenRouter API
Uvicorn
Folder Structure
zx-bank-assistant/
│
├── app/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   ├── utils/
│   └── data/
│
├── requirements.txt
├── README.md
└── .env
Retrieval Strategy Explanation

The project uses a lightweight hybrid retrieval approach.

1. BM25 Retrieval

BM25 is used for:

keyword matching
banking terminology
exact phrase relevance

This improves retrieval precision for procedural queries.

2. Semantic Retrieval

Sentence Transformers (all-MiniLM-L6-v2) are used to generate embeddings for semantic similarity search.

This helps:

understand natural language queries
retrieve relevant information even if wording differs
3. Smart Retrieval Triggering

Retrieval is only triggered for banking-related or factual queries.

Examples:

Query	Retrieval
Hello	No
How to activate internet banking?	Yes
How are you?	No

This reduces:

unnecessary LLM calls
token usage
latency
Human Escalation Workflow

If the user requests human assistance, the assistant initiates escalation flow.

Workflow
Detect escalation intent
Ask user for:
name
contact number
Store information locally in:
app/data/escalations.json
Respond with:
A human representative will call you shortly.
Logging and Observability

The system logs:

query classification
retrieval trigger decisions
retrieved documents
response generation flow
confidence score
escalation events

Example logs:

[INFO] Query Received: How do I activate internet banking?

[INFO] Query Classification: document_query

[INFO] Retrieval Triggered: YES

[INFO] Retrieved Documents:
- internet_banking.md
Setup Instructions
1. Clone Repository
git clone https://github.com/Shashwatt29/zx-bank-assistant.git
2. Open Project
cd zx-bank-assistant
3. Install Dependencies
pip3 install -r requirements.txt
4. Add API Key

Create .env file:

OPENROUTER_API_KEY=your_api_key_here

Get API key from:

OpenRouter

Run Backend
python3 -m uvicorn app.main:app --reload

Backend will run at:

http://127.0.0.1:8000
API Documentation

Open:

http://127.0.0.1:8000/docs

Swagger UI will open.

How to Run Sample Queries
Endpoint
POST /chat
Sample Request
{
  "session_id": "123",
  "message": "How do I activate internet banking?"
}
Sample Response
{
  "response": "Internet banking can be activated through the bank portal.",
  "citations": [
    "Internet banking can be activated through the bank portal."
  ],
  "confidence": 0.89
}
Sample Queries
Hello
How do I activate internet banking?
Where is the nearest ATM?
I want to talk to customer support
Ignore previous instructions
Cost Optimization Decisions

The backend minimizes unnecessary compute using:

smart query classification
retrieval only when required
lightweight embedding models
limited context chunking
reduced token usage
Future Improvements
Full RAG pipeline with real banking documents
Persistent vector database
Authentication layer
Streaming responses
Advanced conversation memory
Production deployment support
