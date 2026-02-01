# Data Flow & Data Sources

## Data Sources Detailed

### 1. SEC EDGAR (Primary Source)
**URL:** https://www.sec.gov/cgi-bin/browse-edgar

| Data Type | Description | Update Frequency |
|-----------|-------------|------------------|
| 10-K | Annual reports | Yearly |
| 10-Q | Quarterly reports | Quarterly |
| 8-K | Current reports (material events) | As needed |
| DEF 14A | Proxy statements | Yearly |
| 13-F | Institutional holdings | Quarterly |
| Form 4 | Insider transactions | Within 2 days |

**API Endpoints:**
```
# Company search
GET https://efts.sec.gov/LATEST/search-index?q={query}

# Filings list
GET https://data.sec.gov/submissions/CIK{cik}.json

# Filing content
GET https://www.sec.gov/Archives/edgar/data/{cik}/{accession}/{filename}

# XBRL Facts (structured financial data)
GET https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json
```

**Rate Limits:** 10 requests/second (use User-Agent header)

---

### 2. Yahoo Finance API
**Access:** yfinance Python library (unofficial but reliable)

| Data Type | Description | Latency |
|-----------|-------------|---------|
| Price History | OHLCV data | 15-min delay |
| Fundamentals | Income, Balance, Cash Flow | Daily |
| Key Statistics | Ratios, metrics | Daily |
| Analyst Ratings | Buy/Hold/Sell | Daily |
| Earnings Dates | Historical and upcoming | Daily |

**Usage:**
```python
import yfinance as yf
ticker = yf.Ticker("AAPL")
# Price history
hist = ticker.history(period="1y")
# Financials
income_stmt = ticker.financials
balance_sheet = ticker.balance_sheet
cash_flow = ticker.cashflow
# Info
info = ticker.info
```

---

### 3. Alpha Vantage API
**URL:** https://www.alphavantage.co/

| Endpoint | Data | Rate Limit |
|----------|------|------------|
| TIME_SERIES_DAILY | Daily prices | 5/min, 500/day (free) |
| INCOME_STATEMENT | Income statement | 5/min |
| BALANCE_SHEET | Balance sheet | 5/min |
| EARNINGS | EPS data | 5/min |
| NEWS_SENTIMENT | News with sentiment | 5/min |

**Best for:** Sentiment scores on news articles

---

### 4. FRED API (Federal Reserve Economic Data)
**URL:** https://fred.stlouisfed.org/docs/api/

| Series | Description | Use Case |
|--------|-------------|----------|
| GDP | Gross Domestic Product | Macro context |
| UNRATE | Unemployment Rate | Economic health |
| FEDFUNDS | Federal Funds Rate | Interest rate environment |
| T10Y2Y | 10Y-2Y Treasury Spread | Recession indicator |
| CPIAUCSL | Consumer Price Index | Inflation context |

**Usage:**
```python
from fredapi import Fred
fred = Fred(api_key='your_key')
gdp = fred.get_series('GDP')
```

---

### 5. Google Search API (Grounding)
**Service:** Vertex AI Grounding with Google Search

**Use Cases:**
- Recent news not in training data
- Real-time market events
- Fact verification
- Competitive intelligence

```python
from vertexai.generative_models import GenerativeModel, Tool
from vertexai.preview.generative_models import grounding

model = GenerativeModel("gemini-1.5-pro")
google_search_tool = Tool.from_google_search_retrieval(
    grounding.GoogleSearchRetrieval()
)
response = model.generate_content(
    "What are the latest news about Apple's AI strategy?",
    tools=[google_search_tool]
)
```

---

## Data Flow Diagrams

### Flow 1: Document Upload & Processing

```
┌──────────────────────────────────────────────────────────────────────┐
│                        USER UPLOADS DOCUMENT                          │
│                    (10-K PDF, Earnings Slides)                        │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      STREAMLIT FRONTEND                               │
│  • File validation (type, size)                                       │
│  • Generate upload ID                                                 │
│  • Show progress indicator                                            │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │ POST /api/documents/upload
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      CLOUD RUN - API GATEWAY                          │
│  • Authenticate request                                               │
│  • Upload to Cloud Storage                                            │
│  • Publish message to Pub/Sub                                         │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │ Pub/Sub: document-uploaded
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      CLOUD FUNCTION: DOCUMENT PROCESSOR               │
│  • Triggered by Pub/Sub                                               │
│  • Call Document AI for parsing                                       │
│  • Extract text, tables, images                                       │
│  • Store structured output in Firestore                               │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │
                    ┌─────────────┼─────────────┐
                    ▼             ▼             ▼
            ┌────────────┐ ┌────────────┐ ┌────────────┐
            │ Document   │ │  Tables &  │ │ Extracted  │
            │   Text     │ │  Charts    │ │  Metadata  │
            │ (GCS)      │ │ (GCS)      │ │ (Firestore)│
            └────────────┘ └────────────┘ └────────────┘
                                  │
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      DOCUMENT AGENT                                   │
│  • Analyze document structure                                         │
│  • Extract key financial metrics                                      │
│  • Identify sections (MD&A, Risk Factors, etc.)                       │
│  • Generate document summary                                          │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │ Store in BigQuery
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      BIGQUERY - FINANCIAL DATA WAREHOUSE              │
│  • documents table: parsed content, metadata                          │
│  • metrics table: extracted financial metrics                         │
│  • sections table: document sections for RAG                          │
└──────────────────────────────────────────────────────────────────────┘
```

---

### Flow 2: User Query Processing

```
┌──────────────────────────────────────────────────────────────────────┐
│  USER QUERY: "What are the main risk factors for AAPL and how do     │
│               they compare to MSFT?"                                  │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      ORCHESTRATOR AGENT                               │
│                                                                       │
│  Step 1: Query Analysis                                               │
│  ├── Intent: comparative_risk_analysis                                │
│  ├── Entities: [AAPL, MSFT]                                          │
│  └── Required data: risk_factors, peer_comparison                    │
│                                                                       │
│  Step 2: Task Decomposition                                           │
│  ├── Task A: Get AAPL risk factors from latest 10-K                  │
│  ├── Task B: Get MSFT risk factors from latest 10-K                  │
│  ├── Task C: Get market context for both                             │
│  └── Task D: Generate comparative analysis                           │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │ A2A Protocol
                    ┌─────────────┴─────────────┐
                    │      PARALLEL CALLS        │
                    ▼                           ▼
┌────────────────────────────┐   ┌────────────────────────────┐
│    DOCUMENT AGENT          │   │    MARKET DATA AGENT       │
│                            │   │                            │
│ MCP Call: sec_edgar        │   │ MCP Call: market_data      │
│ get_filing(AAPL, 10-K)     │   │ get_key_ratios([AAPL,MSFT])│
│ get_filing(MSFT, 10-K)     │   │ get_prices([AAPL,MSFT])    │
│                            │   │                            │
│ Gemini 3: Extract risk     │   │ Gemini 3: Analyze market   │
│ factors section            │   │ position and volatility    │
└─────────────┬──────────────┘   └─────────────┬──────────────┘
              │                                 │
              └─────────────┬───────────────────┘
                            ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      RISK AGENT                                       │
│                                                                       │
│  Input:                                                               │
│  ├── AAPL risk factors (from Document Agent)                         │
│  ├── MSFT risk factors (from Document Agent)                         │
│  └── Market data (from Market Data Agent)                            │
│                                                                       │
│  Processing:                                                          │
│  ├── Categorize risks (operational, financial, regulatory, etc.)     │
│  ├── Score severity for each risk                                    │
│  ├── Identify unique vs. shared risks                                │
│  └── Generate comparison matrix                                       │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      REPORT AGENT                                     │
│                                                                       │
│  Generate:                                                            │
│  ├── Executive summary                                                │
│  ├── Risk comparison table                                            │
│  ├── Visualization (risk radar chart)                                │
│  ├── Key findings with citations                                     │
│  └── Recommended actions                                              │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      RESPONSE TO USER                                 │
│                                                                       │
│  📊 Risk Factor Comparison: AAPL vs MSFT                             │
│                                                                       │
│  ## Executive Summary                                                 │
│  Apple and Microsoft share 6 common risk categories but differ...    │
│                                                                       │
│  ## Risk Matrix                                                       │
│  | Risk Category    | AAPL Score | MSFT Score | Notes              │ │
│  |------------------|------------|------------|--------------------│ │
│  | Supply Chain     | High       | Medium     | AAPL more exposed  │ │
│  | Regulatory       | Medium     | High       | MSFT antitrust...  │ │
│                                                                       │
│  ## Citations                                                         │
│  [1] AAPL 10-K 2024, Item 1A, Page 12                                │
│  [2] MSFT 10-K 2024, Item 1A, Page 18                                │
└──────────────────────────────────────────────────────────────────────┘
```

---

### Flow 3: Real-time News Integration

```
┌──────────────────────────────────────────────────────────────────────┐
│                      CLOUD SCHEDULER                                  │
│                (Every 15 minutes for watchlist)                       │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │ Trigger
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      NEWS AGGREGATOR FUNCTION                         │
│                                                                       │
│  For each ticker in user watchlists:                                 │
│  ├── Query Google Search API for recent news                         │
│  ├── Query Alpha Vantage News Sentiment                              │
│  └── Query SEC for 8-K filings (material events)                     │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │
                                  ▼
┌──────────────────────────────────────────────────────────────────────┐
│                      SENTIMENT AGENT                                  │
│                                                                       │
│  Processing:                                                          │
│  ├── Analyze sentiment of each news article                          │
│  ├── Detect significant events (earnings, guidance, M&A)             │
│  ├── Calculate aggregate sentiment score                             │
│  └── Identify sentiment shifts from baseline                         │
└─────────────────────────────────┬────────────────────────────────────┘
                                  │
                    ┌─────────────┴─────────────┐
                    ▼                           ▼
            ┌────────────────┐         ┌────────────────┐
            │ Store in       │         │ Trigger Alert  │
            │ BigQuery       │         │ if Significant │
            └────────────────┘         └───────┬────────┘
                                               │
                                               ▼
                                    ┌────────────────────┐
                                    │ Pub/Sub: alerts    │
                                    │ → Push Notification│
                                    │ → Email            │
                                    │ → Dashboard Update │
                                    └────────────────────┘
```

