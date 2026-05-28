# 🚀 Enterprise Knowledge Base Platform

AI-Native Multi-Agent Enterprise Intelligence Platform powered by:

* FastAPI
* Streamlit
* AutoGen Multi-Agent System
* LangChain
* FAISS Vector Search
* SQLite
* Redis Memory
* Groq LLMs

---

# 📦 Project Setup

## 1️⃣ Clone Repository

```bash
git clone <your-repository-url>

cd Enterprise_KB
```

---

# 🐍 Create Virtual Environment

## macOS / Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

## Windows

```bash
python -m venv venv

venv\Scripts\activate
```

---

# 📥 Install Dependencies

## Backend Dependencies

```bash
cd Backend

pip install -r requirements.txt
```

## Frontend Dependencies

```bash
cd ../Frontend

pip install -r requirements.txt
```

---

# ⚙️ Configure Environment Variables

Create a `.env` file in the root directory.

Example:

```env
GROQ_API_KEY=your_groq_api_key

REDIS_HOST=localhost

REDIS_PORT=6379
```

---

# 🧠 Start Redis Server

## macOS (Homebrew)

```bash
brew services start redis
```

## Linux

```bash
sudo service redis-server start
```

## Windows

Use Redis Docker container or Redis Windows installation.

---

# ▶️ Run Backend API

Open terminal inside `Backend` folder:

```bash
uvicorn app.api.main:app --reload
```

Backend will run on:

```text
http://127.0.0.1:8000
```

Swagger API Docs:

```text
http://127.0.0.1:8000/docs
```

---

# 🎨 Run Frontend Dashboard

Open another terminal inside `Frontend` folder:

```bash
streamlit run dashboard.py
```

Frontend will run on:

```text
http://localhost:8501
```

---

# 🐳 Run Using Docker (Optional)

## Build Containers

```bash
docker-compose build --no-cache
```

## Start Containers

```bash
docker-compose up
```

---

# 📂 Knowledge Ingestion

Supported formats:

* CSV
* TXT
* PDF

Upload enterprise documents through:

```text
Knowledge Ingestion
```

module in dashboard.

---

# 🧪 Run Benchmark Suite

Go to:

```text
Agent Benchmarking
```

inside dashboard and click:

```text
Run Benchmark Suite
```

This evaluates:

* Retrieval Accuracy
* Query Latency
* Agent Consensus
* AI Reliability
* Workflow Stability

---

# 🧠 Enterprise AI Features

## Multi-Agent Architecture

* Retriever Agent
* Analyst Agent
* Validator Agent
* Consensus Engine

## Observability

* Latency Monitoring
* Token Tracking
* Cost Analytics
* Success Rate Monitoring

## AI Capabilities

* Dynamic Text2SQL
* Retrieval-Augmented Generation (RAG)
* Vector Search
* Enterprise Query Processing

---

# 🛠 Common Fixes

## Redis Connection Error

Start Redis server:

```bash
brew services start redis
```

---

## Streamlit Warning

Replace:

```python
use_container_width=True
```

with:

```python
width="stretch"
```

---

## ModuleNotFoundError

Make sure you are running commands from correct folders:

Backend:

```bash
cd Backend
```

Frontend:

```bash
cd Frontend
```

---

# 📌 Recommended Development Workflow

## Terminal 1 — Redis

```bash
brew services start redis
```

## Terminal 2 — Backend

```bash
cd Backend

uvicorn app.api.main:app --reload
```

## Terminal 3 — Frontend

```bash
cd Frontend

streamlit run dashboard.py
```

---

# 📊 Tech Stack

| Layer         | Technology            |
| ------------- | --------------------- |
| Frontend      | Streamlit             |
| Backend       | FastAPI               |
| LLM Framework | AutoGen               |
| AI Retrieval  | LangChain             |
| Vector DB     | FAISS                 |
| Database      | SQLite                |
| Memory        | Redis                 |
| Embeddings    | Sentence Transformers |
| LLM           | Groq                  |

---

# 🚀 Future Improvements

* Real-time Agent Streaming
* Live AI Observability
* Multi-Database Support
* Enterprise Authentication
* Kubernetes Deployment
* Cloud Vector Database
* Production Monitoring
* Agent Memory Optimization

---

# 👨‍💻 Author

Built for AI-Native Enterprise Intelligence Systems.
# Enterprise_kb
