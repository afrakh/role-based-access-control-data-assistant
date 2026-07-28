# RBAC-RAG — AI Assistant with Role-Based Access Control

An internal AI assistant that answers employee questions using company documents — with strict role-based access control, prompt injection defense, and automated groundedness verification to prevent hallucination.

## Overview

This project combines Retrieval-Augmented Generation (RAG) with grade security:

- Employees only retrieve documents relevant to their department/role (HR, Finance, Marketing, Engineering, CEO).
- Every query passes through a security layer that detects prompt injection, jailbreak attempts, and role escalation.
- Every generated answer is verified against the retrieved documents before being shown to the user.
- A custom evaluation framework scores the system's answers against a reference dataset (Faithfulness, Relevance, Conciseness).

---

## Architecture

```
Frontend (React)
      │  JWT Token
      ▼
Backend API (FastAPI)
  /login  → verifies credentials, issues JWT
  /chat   → verifies JWT, extracts role, calls RAG pipeline
      ▼
RAG Pipeline
  1. Intent Preprocessor   → skip pipeline for greetings/thanks
  2. Prompt Guard          → block malicious/injection queries
  3. RBAC Retriever        → role-filtered vector search (Chroma)
  4. Reranker              → CrossEncoder re-scoring of top chunks
  5. Answer Generation     → LLM generates answer from context
  6. Groundedness Guard    → verifies answer is supported by context
      ▼
ChromaDB (documents tagged by department)
```

---

## Tech Stack

**Backend / Orchestration**
- Python, FastAPI
- LangChain
- LangSmith (tracing)

**LLMs**
- Google Gemini (answer generation)
- Groq (Prompt Guard, Groundedness, Evaluation Judge)

**Retrieval**
- ChromaDB (vector store)
- HuggingFace Sentence-Transformers (`all-MiniLM-L6-v2`) — embeddings
- CrossEncoder reranker (`BAAI/bge-reranker-base`)

**Security**
- Role-Based Access Control (RBAC)
- JWT authentication
- Custom Prompt Guard (LLM-based / local classifier)

**Frontend**
- React, Axios, React Router, FontAwesome

**Evaluation**
- Custom LLM-as-judge evaluation framework (Faithfulness / Relevance / Conciseness)

---

## 📁 Project Structure

```
rbac_project/
├── backend/
│   ├── api.py                     # FastAPI app (login, chat endpoints)
│   ├── rag_chain.py                # Main RAG pipeline orchestration
│   ├── rbac.py                     # Role → department permission mapping
│   ├── retriever.py                # RBAC-filtered document retrieval
│   ├── reranker.py                  # CrossEncoder reranking
│   ├── embed.py                     # Embedding generation + ChromaDB setup
│   ├── users.py                     # Demo user list
│   ├── evaluation_dataset.py        # Evaluation Q&A dataset
│   ├── guardrails/
│   │   ├── models.py                 # Prompt Guard schema
│   │   ├── prompt.py                 # Prompt Guard instructions
│   │   ├── prompt_guard.py           # Prompt Guard logic
│   │   ├── groundedness_model.py     # Groundedness result schema
│   │   ├── groundedness_prompt.py    # Groundedness check instructions
│   │   └── groundedness_guard.py     # Groundedness verification logic
│   ├── utilities/
│   │   └── preprocessor.py          # Intent classification (greetings, etc.)
│   └── rag_evaluator/
│       ├── judge_model.py            # Evaluation judge schema
│       ├── judge_prompt.py           # Evaluation judge instructions
│       └── evaluator.py              # Runs evaluation, saves results to CSV
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatWindow.jsx
│   │   │   ├── DetailsPanel.jsx
│   │   │   ├── Message.jsx
│   │   │   └── Navbar.jsx
│   │   ├── pages/
│   │   │   ├── Chat.jsx
│   │   │   └── Login.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   └── styles/
│   │       ├── chat.css
│   │       └── login.css
│
├── .env.example
├── .gitignore
└── README.md
```

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

### 2. Backend setup
```bash
cd backend
```

Run the backend:
```bash
uvicorn api:app --reload
```

### 3. Frontend setup
```bash
cd frontend
npm install
npm run dev
```

---

## Security Notes

- All document retrieval is filtered at the vector-database level based on the authenticated user's role.
- Passwords in `users.py` are stored in plain text for demo purposes only — this should be replaced with hashed passwords (e.g. bcrypt) before any real deployment.


## Future Improvements

- Document upload feature for dynamically adding new department-tagged content
- Fine-grained, attribute-based access control beyond department-level RBAC

## Tutorial
[▶️ Watch Demo Video]([https://drive.google.com/file/d/YOUR_FILE_ID/view](https://drive.google.com/file/d/1uY0fDrlixw3F_94kf5zcLD50wYfY1bSF/view?usp=sharing))

