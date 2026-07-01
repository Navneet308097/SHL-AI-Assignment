# SHL AI Assessment Recommender

An AI-powered recommendation system that suggests suitable SHL assessments based on user requirements using FastAPI, LangChain, and Groq Llama 3.1.

---

## Features

- FastAPI REST API
- Groq Llama 3.1 (8B Instant)
- Assessment recommendation engine
- Stateless conversation flow
- JSON-based assessment catalog
- Swagger API documentation
- Health check endpoint
- Docker support

---

## Project Structure

```
SHL-AI-Assignment
│
├── app/
├── data/
├── tests/
├── Dockerfile
├── requirements.txt
├── README.md
├── approach.md
└── run_scraper.py
```

---

## Installation

```bash
git clone <repository-url>

cd SHL-AI-Assignment

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## Available Endpoints

### Health Check

```
GET /health
```

Response

```json
{
    "status": "ok"
}
```

---

### Chat

```
POST /chat
```

Example Request

```json
{
  "messages": [
    {
      "role": "user",
      "content": "I need a Python assessment"
    }
  ]
}
```

Example Response

```json
{
  "reply": "Here are the best SHL assessments based on your requirements.",
  "recommendations": [
    {
      "name": "Python",
      "url": "https://www.shl.com/solutions/products/product-catalog/",
      "test_type": "Programming"
    }
  ],
  "end_of_conversation": true
}
```

---

## Tech Stack

- Python
- FastAPI
- LangChain
- Groq Llama 3.1
- Playwright
- Docker

---

## Notes

The project includes a scraper module.

Due to SHL website anti-bot protection, the current implementation uses a sample assessment catalog (`data/shl_catalog.json`) to demonstrate the recommendation pipeline while preserving the overall system architecture.

---

## Future Improvements

- Live SHL catalog synchronization
- Semantic search using embeddings
- FAISS vector database
- Better ranking algorithm
- Multi-turn conversation support