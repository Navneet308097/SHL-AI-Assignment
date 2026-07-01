# SHL AI Assessment Recommendation System - Approach

## Overview

This project is a FastAPI-based AI-powered recommendation system that suggests relevant SHL assessments based on a user's requirements. The application combines a rule-based retriever with a Large Language Model (Groq Llama 3.1) to provide recommendations and ask follow-up questions whenever the user's request is ambiguous.

---

## Architecture

```
User
   |
   v
FastAPI REST API
   |
   v
Retriever
   |
   +------> SHL Assessment Catalog (JSON)
   |
   v
Groq Llama 3.1
   |
   v
JSON Response
```

---

## Workflow

1. User sends a query to the `/chat` endpoint.
2. The retriever searches the assessment catalog for relevant assessments.
3. If matching assessments are found, they are returned in the response.
4. If insufficient information is available, the LLM generates a clarification question.
5. The API returns a structured JSON response containing:
   - Reply
   - Recommended assessments
   - Conversation completion status

---

## Technologies Used

- Python 3.13
- FastAPI
- LangChain
- Groq Llama 3.1
- Pydantic
- JSON-based Retrieval
- Uvicorn

---

## Current Retrieval Strategy

The current implementation performs keyword-based matching against the assessment catalog stored in `data/shl_catalog.json`.

This keeps the system lightweight, easy to understand, and efficient for demonstration purposes.

---

## Future Improvements

- Integrate semantic search using sentence embeddings
- FAISS vector database
- Automatic synchronization with SHL catalog
- Better ranking algorithm
- Multi-turn conversation memory
- Docker deployment
- Unit and integration testing