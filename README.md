# Institute 360 – RAG-Based College Information Chatbot

## Project Overview

Institute 360 is an AI-powered college information chatbot that helps students obtain information about their institution through natural language conversations.

The chatbot uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from college documents and generate meaningful responses using a Large Language Model (LLM).

## Technologies Used

- **Python** – Backend programming
- **FastAPI** – Backend API framework
- **Qdrant** – Vector database
- **Sentence Transformers** – Text embedding generation
- **all-MiniLM-L6-v2** – Embedding model
- **Ollama (Llama 3.2:3b)** – Language model
- **HTML, CSS, JavaScript** – Frontend development

## Key Features

- Document ingestion
- Text chunking
- Embedding generation
- Vector storage using Qdrant
- Semantic search and retrieval
- Retrieval-Augmented Generation (RAG)
- AI-powered response generation
- FastAPI integration
- Interactive chatbot frontend
- Conversation history
- Source references for responses

## System Workflow

1. College documents are uploaded and processed.
2. Documents are divided into smaller text chunks.
3. Sentence Transformers generate embeddings.
4. Embeddings are stored in Qdrant.
5. User questions are converted into embeddings.
6. Semantic search retrieves relevant information.
7. Retrieved information is added to the RAG prompt.
8. Ollama generates an answer using the retrieved context.
9. The chatbot displays the answer with source references.

## Project Structure

```text
institute-360-rag-chatbot/
│
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routers/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── frontend/
│   ├── college_knowledge.txt
│   └── requirements.txt
│
└── README.md
```

## Project Status

Core development and integration have been completed.

- Document processing: Completed
- Vector database integration: Completed
- Semantic retrieval: Completed
- RAG implementation: Completed
- Backend integration: Completed
- Frontend integration: Completed
- Chatbot testing: Completed

Deployment and hosted service configuration are pending.

## Future Deployment

- Deploy the FastAPI backend.
- Host the frontend.
- Configure a hosted language model.
- Configure a hosted vector database.
- Generate a public chatbot URL.

## Project Repository

GitHub: https://github.com/nuaiintern001-art/institute-360-rag-chatbot

---

**Institute 360 – Making College Information Accessible Through AI.**
