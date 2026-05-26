# Enterprise Knowledge Base with AutoGen Multi-Agent System

An enterprise-grade AI knowledge platform built using Microsoft AutoGen, Groq LLMs, hybrid SQL + RAG retrieval, persistent memory, and real-time multi-agent orchestration.

This platform enables multiple AI agents to collaboratively answer enterprise queries using structured databases and unstructured documents.

---

# Features

## Multi-Agent AI Workflow
- Retriever Agent
- Analyst Agent
- Debate Analyst Agent
- Fact Checker Agent
- Synthesizer Agent

## Hybrid Retrieval
- SQL Database Queries
- Vector Search (FAISS)
- Hybrid SQL + RAG Routing
- Dynamic Text2SQL Generation

## Enterprise AI Features
- Real-Time Agent Streaming
- Persistent Redis Memory
- Cross-Session Context Handling
- AI Response Validation
- Hallucination Risk Detection
- Confidence Scoring
- Debate Mode

## Enterprise Dashboard
- Modern AI Workspace UI
- Live Agent Workflow
- AI Observability Metrics
- Query History
- Vector Explorer
- Knowledge Ingestion Panel

---

# Technology Stack

| Category | Technologies |
|---|---|
| Multi-Agent Framework | AutoGen |
| LLM Provider | Groq |
| Retrieval | FAISS, LangChain |
| Structured Data | SQLite, SQLAlchemy |
| Memory | Redis |
| Frontend | Streamlit |
| Monitoring | Plotly |
| Embeddings | SentenceTransformers |

---

# Project Structure

```text
Enterprise_KB/
│
├── app/
│   │
│   ├── agents/
│   │   ├── analyst.py
│   │   ├── analyst_b.py
│   │   ├── fact_checker.py
│   │   ├── retriever.py
│   │   └── synthesizer.py
│   │
│   ├── core/
│   │   ├── model_client.py
│   │   ├── query_pipeline.py
│   │   └── team.py
│   │
│   ├── database/
│   │   ├── db.py
│   │   └── enterprise.db
│   │
│   ├── ingestion/
│   │   └── document_ingestion.py
│   │
│   ├── memory/
│   │   └── memory_manager.py
│   │
│   ├── monitoring/
│   │   └── metrics.py
│   │
│   ├── retrieval/
│   │   ├── sql_router.py
│   │   ├── sql_validator.py
│   │   ├── text2sql.py
│   │   └── vector_store.py
│   │
│   ├── tools/
│   │   ├── retrieval_tools.py
│   │   └── vector_tools.py
│   │
│   └── validation/
│       └── response_validator.py
│
├── data/
│   ├── structured/
│   └── unstructured/
│
├── tests/
│   ├── test_retrieval.py
│   ├── test_text2sql.py
│   ├── test_advanced_rag.py
│   └── test_ingestion.py
│
├── dashboard.py
├── run.py
├── requirements.txt
├── docker-compose.yml
├── .env.example
├── README.md
└── .gitignore

## Installation

1. Clone the repository

```bash
git clone <your_repo_url>
cd Enterprise_KB
```

2. Create a virtual environment

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Configure environment variables

Create a `.env` file from `.env.example` and add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

## Redis Setup

This project uses Redis for persistent memory.

```bash
docker-compose up -d
```

Verify Redis is running:

```bash
docker ps
```

## Usage

Start the dashboard:

```bash
streamlit run dashboard.py
```

Open the dashboard at:

`http://localhost:8501`

Run the backend workflow:

```bash
python run.py
```

## Testing

Run individual tests:

```bash
python tests/test_retrieval.py
python tests/test_text2sql.py
python tests/test_advanced_rag.py
```

## System Workflow

```text
User Query
    ↓
Retriever Agent
    ↓
SQL / Vector Routing
    ↓
Analyst Agent
    ↓
Debate Analyst Agent
    ↓
Fact Checker Agent
    ↓
Synthesizer Agent
    ↓
Validated Enterprise Response
```

## Enterprise Capabilities

- Real-time agent streaming
- Hybrid SQL + RAG retrieval
- Persistent Redis memory
- AI validation engine
- Observability metrics

## Project Status

### Completed User Stories
- Mansidak Singh: US-01 → US-07
- Atia Naim: US-08 → US-16

### Remaining Work
- Shashank Kumar: US-17 Performance KPI Tracking
- US-18 Debate Mode Refinement
- US-19 Cost Tracking
- US-20 Agent Benchmarking
- US-21 API Integration
- US-22 End-to-End Testing
- US-23 Technical Documentation
- US-24 Deployment

### Future Improvements
- API layer with FastAPI
- Cloud deployment
- Agent benchmarking
- Cost tracking
- Enterprise authentication
- Advanced vector explorer
- Multi-user workspace support

## Contributors
- Atia Naim
- Mansidak Singh
- Shashank Kumar

## License

This project is intended for educational and research purposes.