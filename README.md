# 🧠 AI Research Assistant — Production-Grade RAG System

An AI research assistant** that performs real-time web search, generates grounded answers with **citations**, and follows a **multi-step orchestration pipeline**.

> Designed to demonstrate how modern AI systems are actually built — not just prompt → response, but **retrieval → reasoning → traceability**.

---

📌 **Example Query**

```
What are the latest trends in AI in healthcare?
```

📌 **Response**

```json
{
  "answer": "AI is rapidly transforming healthcare through applications such as diagnostics, drug discovery, and patient monitoring...",
  "citations": [
    {
      "title": "AI in Healthcare - McKinsey",
      "url": "https://..."
    }
  ]
}
```

---

## 🧠 Key Capabilities

* 🔍 Real-time Web Retrieval (Tavily)
* 🧠 LLM-based Reasoning & Summarization (Llama 3 via Ollama)
* 📎 Grounded Responses with Citations
* 📊 Structured JSON Output (Deterministic)
* 🔄 Multi-step Orchestration (LangGraph)
* 🪵 Structured Logging for Traceability
* ⚙️ Modular & Extensible Architecture

---

## 🏗 Architecture

```
User Query
   ↓
Web Search (Tavily)
   ↓
Source Filtering
   ↓
LLM Summarization (Structured Output)
   ↓
Citation Mapping
   ↓
Response
   ↓
Logging / Observability
```

---

## 🔄 Execution Flow

```
Query → Search → Process → Summarize → Cite → Respond
```

---

## 📁 Project Structure

```
ai-research-assistant/
│
├── app.py
├── config.py
│
├── agent/
│   ├── graph.py
│   ├── nodes.py
│   └── state.py
│
├── services/
│   ├── search.py
│   ├── summarizer.py
│   └── citation.py
│
├── utils/
│   └── logger.py
│
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd ai-research-assistant
```

### 2. Create virtual environment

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

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup environment variables

Create `.env` file:

```
TAVILY_API_KEY=your_api_key_here
```

---

### 5. Run Ollama

```bash
ollama run llama3
```

---

### 6. Start server

```bash
uvicorn app:app --reload
```

---

## 📌 API

### GET `/ask?q=your-query`

Example:

```
http://127.0.0.1:8000/ask?q=latest AI trends
```

---

## 🧠 Design Principles

* Grounded AI → answers backed by sources
* Deterministic Outputs → structured JSON responses
* Separation of Concerns → modular services
* Extensibility → plug new tools easily
* Production Thinking → logging, orchestration, reliability



---

## 👨‍💻 Author

**Madhan Chandrasekar**
Backend Engineer → AI Systems 🚀
