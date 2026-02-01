# System Architecture

## High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              STREAMLIT FRONTEND                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │ Chat Interface│  │Doc Upload   │  │ Dashboard    │  │ Report View  │    │
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘    │
└─────────────────────────────────────┬───────────────────────────────────────┘
                                      │ HTTPS/WebSocket
                                      ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         GOOGLE CLOUD RUN - API GATEWAY                       │
│                              (FastAPI Backend)                               │
└─────────────────────────────────────┬───────────────────────────────────────┘
                                      │
                    ┌─────────────────┼─────────────────┐
                    ▼                 ▼                 ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                           ORCHESTRATOR AGENT                                 │
│                    (A2A Protocol - Agent Coordinator)                        │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │  • Receives user queries                                             │   │
│  │  • Decomposes into sub-tasks                                         │   │
│  │  • Routes to specialist agents via A2A                               │   │
│  │  • Aggregates responses                                              │   │
│  │  • Generates final output                                            │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────┬───────────────────────────────────────┘
                                      │ Google A2A Protocol
        ┌──────────────┬──────────────┼──────────────┬──────────────┐
        ▼              ▼              ▼              ▼              ▼
┌──────────────┐┌──────────────┐┌──────────────┐┌──────────────┐┌──────────────┐
│  DOCUMENT    ││   MARKET     ││  SENTIMENT   ││   RISK       ││  REPORT      │
│   AGENT      ││   DATA       ││   AGENT      ││   AGENT      ││  GENERATOR   │
│              ││   AGENT      ││              ││              ││   AGENT      │
│ • Parse PDFs ││ • Prices     ││ • News       ││ • Red flags  ││ • Summaries  │
│ • Extract    ││ • Financials ││ • Earnings   ││ • Peer       ││ • Thesis     │
│   tables     ││ • Ratios     ││   tone       ││   compare    ││ • Charts     │
│ • OCR images ││ • Trends     ││ • Social     ││ • Compliance ││ • Export     │
└──────┬───────┘└──────┬───────┘└──────┬───────┘└──────┬───────┘└──────┬───────┘
       │               │               │               │               │
       └───────────────┴───────────────┼───────────────┴───────────────┘
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                            MCP SERVER LAYER                                  │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│  │ SEC EDGAR   │ │ Market Data │ │ Search &    │ │ Storage     │           │
│  │ MCP Server  │ │ MCP Server  │ │ News MCP    │ │ MCP Server  │           │
│  └──────┬──────┘ └──────┬──────┘ └──────┬──────┘ └──────┬──────┘           │
└─────────┼───────────────┼───────────────┼───────────────┼───────────────────┘
          ▼               ▼               ▼               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                           EXTERNAL DATA SOURCES                              │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐          │
│  │SEC EDGAR │ │ Yahoo    │ │ Google   │ │ Alpha    │ │ FRED     │          │
│  │  API     │ │ Finance  │ │ Search   │ │ Vantage  │ │ API      │          │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └──────────┘          │
└─────────────────────────────────────────────────────────────────────────────┘
                                       │
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                        GOOGLE CLOUD DATA LAYER                               │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│  │  BigQuery   │ │   Cloud     │ │  Firestore  │ │  Document   │           │
│  │ (Analytics) │ │  Storage    │ │  (Sessions) │ │     AI      │           │
│  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘           │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Multi-Agent Architecture (Google A2A Protocol)

### What is A2A (Agent-to-Agent)?
Google's A2A protocol enables agents to:
- Discover each other's capabilities
- Communicate using standardized messages
- Delegate tasks and receive results
- Maintain context across interactions

### Agent Definitions

```json
{
  "agents": [
    {
      "name": "orchestrator",
      "description": "Coordinates all agents and manages workflow",
      "capabilities": ["task_decomposition", "routing", "aggregation"],
      "endpoint": "https://orchestrator-agent-xxxxx.run.app"
    },
    {
      "name": "document_agent",
      "description": "Processes SEC filings and financial documents",
      "capabilities": ["pdf_parsing", "table_extraction", "ocr"],
      "endpoint": "https://document-agent-xxxxx.run.app"
    },
    {
      "name": "market_data_agent",
      "description": "Retrieves and analyzes market data",
      "capabilities": ["price_history", "fundamentals", "ratios"],
      "endpoint": "https://market-agent-xxxxx.run.app"
    },
    {
      "name": "sentiment_agent",
      "description": "Analyzes sentiment from text and audio",
      "capabilities": ["news_sentiment", "earnings_tone", "social_analysis"],
      "endpoint": "https://sentiment-agent-xxxxx.run.app"
    },
    {
      "name": "risk_agent",
      "description": "Identifies and assesses risk factors",
      "capabilities": ["risk_extraction", "peer_comparison", "red_flags"],
      "endpoint": "https://risk-agent-xxxxx.run.app"
    },
    {
      "name": "report_agent",
      "description": "Generates formatted reports and visualizations",
      "capabilities": ["summary_generation", "chart_creation", "export"],
      "endpoint": "https://report-agent-xxxxx.run.app"
    }
  ]
}
```

### A2A Message Flow Example

```
User Query: "Analyze AAPL's latest earnings"

1. Orchestrator receives query
   └─► Decomposes into sub-tasks:
       ├── Task 1: Get latest 10-Q filing
       ├── Task 2: Get earnings call transcript
       ├── Task 3: Get stock price data
       └── Task 4: Get recent news

2. Orchestrator sends A2A messages:
   ├─► Document Agent: "fetch_filing(AAPL, 10-Q, latest)"
   ├─► Document Agent: "fetch_transcript(AAPL, latest)"
   ├─► Market Data Agent: "get_prices(AAPL, 90d)"
   └─► Sentiment Agent: "analyze_news(AAPL, 7d)"

3. Agents process and return results via A2A

4. Orchestrator aggregates:
   └─► Report Agent: "generate_earnings_report(all_data)"

5. Final report returned to user
```

---

## MCP Server Architecture

### What is MCP (Model Context Protocol)?
MCP provides a standardized way for LLMs to access external tools and data:
- **Resources**: Data the model can read (files, databases)
- **Tools**: Functions the model can call (APIs, calculations)
- **Prompts**: Pre-built prompt templates

### MCP Servers Implementation

#### 1. SEC EDGAR MCP Server
```python
# Tools exposed:
- get_company_filings(ticker, filing_type, count)
- get_filing_content(accession_number)
- search_filings(query, filing_type, date_range)
- get_company_facts(ticker)  # XBRL structured data

# Resources:
- sec://filings/{ticker}/{filing_type}
- sec://facts/{ticker}
```

#### 2. Market Data MCP Server
```python
# Tools exposed:
- get_stock_price(ticker, period)
- get_financials(ticker, statement_type)
- get_key_ratios(ticker)
- compare_peers(tickers_list)
- get_insider_transactions(ticker)

# Resources:
- market://prices/{ticker}
- market://fundamentals/{ticker}
```

#### 3. Search & News MCP Server
```python
# Tools exposed:
- search_news(query, date_range, sources)
- get_google_trends(keywords)
- search_web(query)  # Grounded search

# Resources:
- news://articles/{query}
- trends://data/{keyword}
```

#### 4. Storage MCP Server
```python
# Tools exposed:
- store_document(content, metadata)
- retrieve_document(doc_id)
- query_documents(filters)
- store_analysis(analysis_data)

# Resources:
- storage://documents/{doc_id}
- storage://analyses/{analysis_id}
```

