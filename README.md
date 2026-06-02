# ✈️ Air India Document Q&A — RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that answers questions about Air India documents using MongoDB Atlas Vector Search, LangChain, and GPT-4o. Ask anything about Air India routes, fact sheets, employee regulations, or historical incidents — and get accurate answers pulled directly from the source documents.

---

## 🏗️ Architecture

```
User Question
     │
     ▼
OpenAI Embeddings (text-embedding-3-large)
     │
     ▼
MongoDB Atlas Vector Search  ──►  Top 3 relevant chunks
     │
     ▼
GPT-4o  ──►  Final Answer
```

**Two-stage pipeline:**

- **Ingestion** (`src/vector_store.py`) — Run once. Loads PDFs → splits into chunks → embeds → stores in MongoDB Atlas.
- **Query** (`main.py`) — Run anytime. Takes user question → retrieves relevant chunks → generates answer via GPT-4o.

---

## 🛠️ Tech Stack

| Component | Technology | Why |
|---|---|---|
| Orchestration | LangChain | Connects retriever, LLM, and prompt into a single chain |
| Vector Database | MongoDB Atlas Vector Search | Combines vector search + document storage in one place |
| Embeddings | OpenAI `text-embedding-3-large` | High-quality 3072-dim embeddings for semantic accuracy |
| LLM | GPT-4o | Best-in-class answer generation |
| PDF Loading | LangChain PyPDFLoader | Extracts text from PDF documents |
| Text Splitting | RecursiveCharacterTextSplitter | 1000-char chunks, 200-char overlap to preserve context |

---

## 📁 Project Structure

```
Rag_Chatbot/
│
├── Data/                          # PDF documents (Air India data)
│   ├── Air India Fact Sheet.pdf
│   ├── Domestic Routes Feb 2025.pdf
│   ├── International Routes Feb 2025.pdf
│   ├── Aiesl Employees service regulation.pdf
│   └── List of Major Air India Disasters.pdf
│
├── src/
│   ├── __init__.py
│   ├── Dataloader.py              # PDF loading, chunking, embedding model
│   ├── vector_store.py            # One-time ingestion into MongoDB Atlas
│   ├── rag_pipeline.py            # Retrieval chain (query time)
│   └── prompt.py                  # System prompt template
│
├── main.py                        # Entry point — ask questions
├── setup.py
├── requirements.txt
└── .env                           # API keys (not committed)
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/Rag_Chatbot.git
cd Rag_Chatbot
```

### 2. Create and activate virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate        # Mac/Linux
.venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the root directory:
```
OPENAI_API_KEY=your_openai_api_key
MONGO_DB_URI=your_mongodb_atlas_connection_string
```

### 5. Configure MongoDB Atlas
- Create a free cluster at [MongoDB Atlas](https://www.mongodb.com/atlas)
- Whitelist your IP under **Network Access**
- Create a Vector Search index named `vector_index` on `langchain_db.test` with 3072 dimensions

---

## 🚀 Running the Project

### Step 1 — Ingest documents (run once)
```bash
python src/vector_store.py
```
This loads all PDFs from the `Data/` folder, chunks them, embeds them, and uploads to MongoDB Atlas. A duplicate guard ensures re-running this won't create duplicate chunks.

### Step 2 — Ask questions
```bash
python main.py
```
```
input your question? What are Air India's domestic routes?
```

---

## 💡 Key Design Decisions

- **Duplicate guard** — `vector_store.py` checks if data already exists before ingesting, preventing duplicate chunks in the database
- **Modular separation** — Ingestion and query pipelines are fully decoupled; you only run ingestion once
- **Chunk overlap** — 200-character overlap between chunks ensures context isn't lost at boundaries
- **Top-k retrieval** — Retrieves top 3 most semantically similar chunks per query (`k=3`)

---

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key |
| `MONGO_DB_URI` | MongoDB Atlas connection string |

---

## 📦 Requirements

See `requirements.txt`. Key packages:
- `langchain`
- `langchain-mongodb`
- `langchain-openai`
- `pymongo`
- `python-dotenv`
- `pypdf`

---

## 🙋 Author

**Purushotham Chintha**  
Self-taught AI/ML practitioner | Hyderabad, India  
[GitHub](https://github.com/Purushotham-Chintha) • [LinkedIn](https://www.linkedin.com/in/purushotham-c-36975b3b0?utm_source=share_via&utm_content=profile&utm_medium=member_android)
