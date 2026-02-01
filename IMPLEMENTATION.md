# Implementation Guide

## Project Structure

```
financial-analyst-copilot/
├── README.md
├── PROJECT_SPEC.md
├── ARCHITECTURE.md
├── DATA_FLOW.md
├── DEMO_SCENARIOS.md
├── IMPLEMENTATION.md
│
├── frontend/                      # Streamlit Application
│   ├── app.py                     # Main Streamlit entry point
│   ├── pages/
│   │   ├── 1_📊_Dashboard.py
│   │   ├── 2_📄_Document_Analysis.py
│   │   ├── 3_💬_Chat.py
│   │   ├── 4_📈_Watchlist.py
│   │   └── 5_📝_Reports.py
│   ├── components/
│   │   ├── chat_interface.py
│   │   ├── document_viewer.py
│   │   ├── chart_components.py
│   │   └── agent_status.py
│   ├── utils/
│   │   └── api_client.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── backend/                       # FastAPI Gateway
│   ├── main.py
│   ├── routers/
│   │   ├── documents.py
│   │   ├── analysis.py
│   │   ├── chat.py
│   │   └── alerts.py
│   ├── models/
│   │   ├── requests.py
│   │   └── responses.py
│   ├── services/
│   │   └── orchestrator.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── agents/                        # A2A Agent Services
│   ├── orchestrator/
│   │   ├── agent.py
│   │   ├── task_decomposer.py
│   │   └── Dockerfile
│   ├── document_agent/
│   │   ├── agent.py
│   │   ├── parsers/
│   │   │   ├── pdf_parser.py
│   │   │   └── table_extractor.py
│   │   └── Dockerfile
│   ├── market_data_agent/
│   │   ├── agent.py
│   │   ├── providers/
│   │   │   ├── yahoo_finance.py
│   │   │   ├── alpha_vantage.py
│   │   │   └── fred.py
│   │   └── Dockerfile
│   ├── sentiment_agent/
│   │   ├── agent.py
│   │   ├── analyzers/
│   │   │   ├── news_analyzer.py
│   │   │   └── earnings_analyzer.py
│   │   └── Dockerfile
│   ├── risk_agent/
│   │   ├── agent.py
│   │   ├── extractors/
│   │   │   └── risk_extractor.py
│   │   └── Dockerfile
│   └── report_agent/
│       ├── agent.py
│       ├── generators/
│       │   ├── thesis_generator.py
│       │   └── chart_generator.py
│       └── Dockerfile
│
├── mcp_servers/                   # MCP Tool Servers
│   ├── sec_edgar/
│   │   ├── server.py
│   │   ├── tools.py
│   │   └── requirements.txt
│   ├── market_data/
│   │   ├── server.py
│   │   ├── tools.py
│   │   └── requirements.txt
│   ├── search_news/
│   │   ├── server.py
│   │   ├── tools.py
│   │   └── requirements.txt
│   └── storage/
│       ├── server.py
│       ├── tools.py
│       └── requirements.txt
│
├── cloud_functions/               # Event-driven Functions
│   ├── document_processor/
│   │   ├── main.py
│   │   └── requirements.txt
│   ├── news_aggregator/
│   │   ├── main.py
│   │   └── requirements.txt
│   └── alert_dispatcher/
│       ├── main.py
│       └── requirements.txt
│
├── infrastructure/                # IaC with Terraform
│   ├── main.tf
│   ├── variables.tf
│   ├── cloud_run.tf
│   ├── bigquery.tf
│   ├── pubsub.tf
│   └── iam.tf
│
├── scripts/
│   ├── deploy.sh
│   ├── seed_data.py
│   └── test_agents.py
│
└── docker-compose.yaml            # Local development
```

---

## Google Cloud Resources

### Required Services

| Service | Purpose | Estimated Cost |
|---------|---------|----------------|
| Cloud Run | Host agents and API | ~$50/month |
| Vertex AI | Gemini 3 API calls | ~$100/month |
| BigQuery | Data warehouse | ~$20/month |
| Cloud Storage | Document storage | ~$5/month |
| Firestore | Session data | ~$10/month |
| Pub/Sub | Message queue | ~$5/month |
| Document AI | PDF parsing | ~$30/month |
| Cloud Functions | Event processing | ~$10/month |
| Secret Manager | API keys | ~$1/month |

**Estimated Total:** ~$230/month for production workload

### BigQuery Schema

```sql
-- Dataset: financial_copilot

-- Table: documents
CREATE TABLE financial_copilot.documents (
  doc_id STRING NOT NULL,
  ticker STRING,
  filing_type STRING,
  filing_date DATE,
  source_url STRING,
  raw_text STRING,
  parsed_sections ARRAY<STRUCT<
    section_name STRING,
    content STRING,
    page_start INT64,
    page_end INT64
  >>,
  extracted_metrics JSON,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
);

-- Table: financial_metrics
CREATE TABLE financial_copilot.financial_metrics (
  metric_id STRING NOT NULL,
  ticker STRING NOT NULL,
  fiscal_year INT64,
  fiscal_quarter INT64,
  metric_name STRING,
  metric_value FLOAT64,
  metric_unit STRING,
  source_doc_id STRING,
  extracted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
);

-- Table: news_sentiment
CREATE TABLE financial_copilot.news_sentiment (
  article_id STRING NOT NULL,
  ticker STRING,
  headline STRING,
  source STRING,
  published_at TIMESTAMP,
  sentiment_score FLOAT64,
  sentiment_label STRING,
  summary STRING,
  url STRING,
  processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
);

-- Table: analysis_cache
CREATE TABLE financial_copilot.analysis_cache (
  cache_key STRING NOT NULL,
  query_hash STRING,
  response JSON,
  tickers ARRAY<STRING>,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
  expires_at TIMESTAMP
);
```

---

## Implementation Phases

### Phase 1: Foundation (Day 1)
**Goal:** Basic infrastructure and single-agent functionality

**Tasks:**
- [ ] Set up Google Cloud project
- [ ] Deploy Streamlit frontend to Cloud Run
- [ ] Create FastAPI backend skeleton
- [ ] Implement SEC EDGAR MCP server
- [ ] Basic document upload and parsing

**Deliverable:** Upload a 10-K and ask simple questions

### Phase 2: Multi-Agent (Day 2)
**Goal:** A2A protocol implementation with multiple agents

**Tasks:**
- [ ] Implement Orchestrator Agent
- [ ] Implement Document Agent
- [ ] Implement Market Data Agent
- [ ] Set up A2A communication
- [ ] Add agent status visualization

**Deliverable:** Multi-source query processing

### Phase 3: Polish (Day 3)
**Goal:** Demo-ready application

**Tasks:**
- [ ] Implement Sentiment Agent
- [ ] Implement Report Generator
- [ ] Add Investment Thesis feature
- [ ] Create dashboards and visualizations
- [ ] Test all demo scenarios

**Deliverable:** Full demo-ready application

---

## Key Code Snippets

### Gemini 3 with Vertex AI

```python
# agents/base_agent.py
import vertexai
from vertexai.generative_models import GenerativeModel, Part
from google.cloud import aiplatform

class BaseAgent:
    def __init__(self, project_id: str, location: str = "us-central1"):
        vertexai.init(project=project_id, location=location)
        self.model = GenerativeModel("gemini-2.0-flash")  # Or gemini-3 when available
        
    async def generate(self, prompt: str, context: list = None) -> str:
        contents = []
        if context:
            contents.extend(context)
        contents.append(prompt)
        
        response = await self.model.generate_content_async(
            contents,
            generation_config={
                "temperature": 0.2,
                "max_output_tokens": 8192,
            }
        )
        return response.text
    
    async def analyze_document(self, document_bytes: bytes, query: str) -> str:
        """Multimodal analysis of documents"""
        document_part = Part.from_data(document_bytes, mime_type="application/pdf")
        
        response = await self.model.generate_content_async([
            document_part,
            f"Analyze this document and answer: {query}"
        ])
        return response.text
```

### A2A Protocol Implementation

```python
# agents/a2a_protocol.py
from dataclasses import dataclass
from typing import Any, Optional
import httpx
import json

@dataclass
class A2AMessage:
    sender: str
    receiver: str
    task_id: str
    action: str
    payload: dict
    context: Optional[dict] = None

@dataclass
class A2AResponse:
    task_id: str
    status: str  # "completed", "failed", "pending"
    result: Any
    error: Optional[str] = None

class A2AClient:
    def __init__(self, agent_registry: dict):
        self.registry = agent_registry  # {"agent_name": "endpoint_url"}
        self.client = httpx.AsyncClient(timeout=120.0)
    
    async def send_task(self, message: A2AMessage) -> A2AResponse:
        endpoint = self.registry.get(message.receiver)
        if not endpoint:
            return A2AResponse(
                task_id=message.task_id,
                status="failed",
                result=None,
                error=f"Unknown agent: {message.receiver}"
            )
        
        response = await self.client.post(
            f"{endpoint}/a2a/task",
            json={
                "sender": message.sender,
                "task_id": message.task_id,
                "action": message.action,
                "payload": message.payload,
                "context": message.context
            }
        )
        
        data = response.json()
        return A2AResponse(**data)
    
    async def broadcast(self, message: A2AMessage, agents: list[str]) -> list[A2AResponse]:
        """Send same task to multiple agents in parallel"""
        import asyncio
        tasks = []
        for agent in agents:
            msg = A2AMessage(
                sender=message.sender,
                receiver=agent,
                task_id=f"{message.task_id}_{agent}",
                action=message.action,
                payload=message.payload,
                context=message.context
            )
            tasks.append(self.send_task(msg))
        return await asyncio.gather(*tasks)
```

### MCP Server Template

```python
# mcp_servers/sec_edgar/server.py
from mcp.server import Server
from mcp.types import Tool, TextContent
import httpx

app = Server("sec-edgar-mcp")

SEC_BASE_URL = "https://data.sec.gov"
HEADERS = {"User-Agent": "FinancialCopilot/1.0 (contact@example.com)"}

@app.tool()
async def get_company_filings(
    ticker: str,
    filing_type: str = "10-K",
    count: int = 5
) -> list[dict]:
    """
    Retrieve SEC filings for a company.
    
    Args:
        ticker: Stock ticker symbol (e.g., AAPL)
        filing_type: Type of filing (10-K, 10-Q, 8-K, etc.)
        count: Number of filings to retrieve
    
    Returns:
        List of filing metadata with accession numbers
    """
    # First, get CIK from ticker
    cik = await get_cik_from_ticker(ticker)
    
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{SEC_BASE_URL}/submissions/CIK{cik}.json",
            headers=HEADERS
        )
        data = response.json()
        
        filings = []
        recent = data.get("filings", {}).get("recent", {})
        
        for i, form in enumerate(recent.get("form", [])):
            if form == filing_type and len(filings) < count:
                filings.append({
                    "accession_number": recent["accessionNumber"][i],
                    "filing_date": recent["filingDate"][i],
                    "form": form,
                    "primary_document": recent["primaryDocument"][i],
                })
        
        return filings

@app.tool()
async def get_filing_content(accession_number: str, ticker: str) -> str:
    """
    Retrieve the full text content of an SEC filing.
    
    Args:
        accession_number: SEC accession number
        ticker: Stock ticker (needed for CIK lookup)
    
    Returns:
        Full text content of the filing
    """
    cik = await get_cik_from_ticker(ticker)
    accession_formatted = accession_number.replace("-", "")
    
    async with httpx.AsyncClient() as client:
        # Get filing index to find primary document
        index_url = f"{SEC_BASE_URL}/Archives/edgar/data/{cik}/{accession_formatted}/index.json"
        index_response = await client.get(index_url, headers=HEADERS)
        
        # Find and fetch the primary document
        # ... implementation details
        
        return filing_text

@app.tool()
async def get_company_facts(ticker: str) -> dict:
    """
    Retrieve structured XBRL financial facts for a company.
    
    Args:
        ticker: Stock ticker symbol
    
    Returns:
        Structured financial data from XBRL filings
    """
    cik = await get_cik_from_ticker(ticker)
    
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{SEC_BASE_URL}/api/xbrl/companyfacts/CIK{cik}.json",
            headers=HEADERS
        )
        return response.json()

async def get_cik_from_ticker(ticker: str) -> str:
    """Convert ticker symbol to CIK number"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://www.sec.gov/files/company_tickers.json",
            headers=HEADERS
        )
        data = response.json()
        
        for entry in data.values():
            if entry["ticker"].upper() == ticker.upper():
                return str(entry["cik_str"]).zfill(10)
        
        raise ValueError(f"Ticker not found: {ticker}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(app.run())
```

### Streamlit Frontend

```python
# frontend/app.py
import streamlit as st
from utils.api_client import APIClient

st.set_page_config(
    page_title="Financial Analyst Co-Pilot",
    page_icon="📊",
    layout="wide"
)

# Custom CSS for professional look
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E3A5F;
    }
    .agent-status {
        padding: 10px;
        border-radius: 8px;
        background: #f0f4f8;
        margin: 5px 0;
    }
    .agent-active {
        border-left: 4px solid #10B981;
    }
    .agent-pending {
        border-left: 4px solid #F59E0B;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "api_client" not in st.session_state:
    st.session_state.api_client = APIClient()

# Sidebar
with st.sidebar:
    st.image("logo.png", width=200)  # Add your logo
    st.markdown("### 🎯 Quick Actions")
    
    ticker = st.text_input("Enter Ticker", placeholder="AAPL")
    
    if st.button("📄 Analyze Latest 10-K"):
        st.session_state.pending_action = ("analyze_filing", ticker, "10-K")
    
    if st.button("📊 Generate Investment Thesis"):
        st.session_state.pending_action = ("generate_thesis", ticker)
    
    if st.button("⚖️ Compare with Peers"):
        st.session_state.pending_action = ("compare_peers", ticker)

# Main content
st.markdown('<p class="main-header">📊 Financial Analyst Co-Pilot</p>', unsafe_allow_html=True)
st.markdown("*AI-powered institutional-grade financial analysis*")

# Chat interface
st.markdown("---")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask about any company, filing, or financial topic..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Show agent status
    with st.chat_message("assistant"):
        status_placeholder = st.empty()
        
        # Simulate agent activity (replace with real API call)
        with status_placeholder.container():
            st.markdown("🤖 **Agents Working...**")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown('<div class="agent-status agent-active">✓ Orchestrator</div>', 
                           unsafe_allow_html=True)
            with col2:
                st.markdown('<div class="agent-status agent-pending">→ Document Agent</div>', 
                           unsafe_allow_html=True)
            with col3:
                st.markdown('<div class="agent-status">○ Report Agent</div>', 
                           unsafe_allow_html=True)
        
        # Get actual response
        response = st.session_state.api_client.chat(prompt)
        
        status_placeholder.empty()
        st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})
```

---

## Deployment Commands

```bash
# Set up Google Cloud project
gcloud config set project YOUR_PROJECT_ID
gcloud services enable \
    run.googleapis.com \
    aiplatform.googleapis.com \
    bigquery.googleapis.com \
    storage.googleapis.com \
    firestore.googleapis.com \
    pubsub.googleapis.com \
    documentai.googleapis.com \
    cloudfunctions.googleapis.com \
    secretmanager.googleapis.com

# Build and deploy backend
cd backend
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/copilot-backend
gcloud run deploy copilot-backend \
    --image gcr.io/YOUR_PROJECT_ID/copilot-backend \
    --platform managed \
    --region us-central1 \
    --allow-unauthenticated

# Build and deploy frontend
cd frontend
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/copilot-frontend
gcloud run deploy copilot-frontend \
    --image gcr.io/YOUR_PROJECT_ID/copilot-frontend \
    --platform managed \
    --region us-central1 \
    --allow-unauthenticated

# Deploy agents
for agent in orchestrator document_agent market_data_agent sentiment_agent risk_agent report_agent; do
    cd agents/$agent
    gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/copilot-$agent
    gcloud run deploy copilot-$agent \
        --image gcr.io/YOUR_PROJECT_ID/copilot-$agent \
        --platform managed \
        --region us-central1 \
        --no-allow-unauthenticated
    cd ../..
done
```

