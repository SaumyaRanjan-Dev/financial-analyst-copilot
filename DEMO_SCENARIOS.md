# Demo Scenarios

## Demo Structure (15-20 minutes total)

### Opening (2 minutes)
- Introduce the problem: "Financial analysts spend 70% of time on data gathering"
- Show the solution: "AI agents that work together to deliver institutional-grade analysis"

---

## Demo 1: Document Intelligence (5 minutes)

### Setup
Pre-load Apple's latest 10-K filing (downloaded from SEC EDGAR)

### Live Demo Steps

**Step 1: Upload Document**
```
Action: Drag and drop AAPL 10-K PDF (100+ pages) into the app
Expected: Progress bar shows Document AI processing
Result: Document parsed and ready in ~30 seconds
```

**Step 2: Ask Questions**
```
Query: "What was Apple's revenue growth year-over-year and what drove it?"

Expected Response:
┌─────────────────────────────────────────────────────────────────┐
│ 📈 Apple Revenue Analysis                                       │
│                                                                 │
│ FY2024 Revenue: $383.3B (+2.1% YoY)                           │
│                                                                 │
│ Key Drivers:                                                    │
│ • Services: $85.2B (+14% YoY) - Largest growth contributor     │
│ • iPhone: $200.6B (-2% YoY) - Mature market headwinds         │
│ • Mac: $29.4B (+2% YoY) - M-series chip refresh               │
│                                                                 │
│ 📊 [Interactive Chart: Revenue by Segment]                     │
│                                                                 │
│ Source: AAPL 10-K 2024, Item 7, Page 23 [View Source]         │
└─────────────────────────────────────────────────────────────────┘
```

**Step 3: Follow-up with Image Understanding**
```
Query: "Looking at the chart on page 45, what trend concerns you most?"

Expected Response:
┌─────────────────────────────────────────────────────────────────┐
│ 📉 Chart Analysis: Geographic Revenue Distribution              │
│                                                                 │
│ The chart shows Greater China revenue declining 8% YoY, now    │
│ representing only 17% of total revenue (down from 19%).        │
│                                                                 │
│ Concerns:                                                       │
│ 1. Huawei resurgence gaining market share                      │
│ 2. Regulatory pressure on foreign tech                         │
│ 3. Consumer preference shifting to local brands                │
│                                                                 │
│ 🔗 Related Risk Factor: Item 1A, "International Operations"    │
└─────────────────────────────────────────────────────────────────┘
```

### Demo Points to Highlight
- ✅ 100+ page document processed in seconds
- ✅ Accurate extraction with page citations
- ✅ Understands charts and images within documents
- ✅ Cross-references between sections automatically

---

## Demo 2: Multi-Source Analysis (5 minutes)

### Live Demo Steps

**Step 1: Ask Complex Question**
```
Query: "Compare NVIDIA's valuation to AMD and Intel. Is NVDA overvalued?"

Expected: Show agents working (visual indicator)
- Document Agent: Fetching 10-K filings...
- Market Data Agent: Pulling current valuations...
- Sentiment Agent: Analyzing recent news...
```

**Step 2: Show Agent Collaboration**
```
Visual Panel Shows:
┌─────────────────────────────────────────────────────────────────┐
│ 🤖 Agent Activity                                               │
│                                                                 │
│ [✓] Orchestrator: Task decomposed into 4 sub-tasks             │
│ [✓] Document Agent: Retrieved 3 10-K filings                   │
│ [✓] Market Data Agent: Fetched current prices & ratios         │
│ [✓] Sentiment Agent: Analyzed 47 news articles                 │
│ [→] Risk Agent: Comparing growth trajectories...               │
│ [ ] Report Agent: Waiting for inputs...                        │
└─────────────────────────────────────────────────────────────────┘
```

**Step 3: Display Results**
```
Expected Response:
┌─────────────────────────────────────────────────────────────────┐
│ 📊 Semiconductor Valuation Comparison                           │
│                                                                 │
│ | Metric          | NVDA    | AMD     | INTC    |              │
│ |-----------------|---------|---------|---------|              │
│ | P/E (TTM)       | 65.2x   | 42.1x   | 14.3x   |              │
│ | P/E (Forward)   | 35.8x   | 28.4x   | 21.2x   |              │
│ | PEG Ratio       | 1.2x    | 1.8x    | 2.1x    |              │
│ | Revenue Growth  | +122%   | +4%     | -14%    |              │
│ | Gross Margin    | 74.0%   | 47.3%   | 43.2%   |              │
│                                                                 │
│ 🎯 Verdict: NVDA Premium Justified by:                         │
│ • AI/Data Center dominance (80% market share)                  │
│ • Superior gross margins (74% vs industry 45%)                 │
│ • PEG ratio of 1.2x suggests fair value given growth          │
│                                                                 │
│ ⚠️ Key Risk: Concentration in AI spending cycle                │
│                                                                 │
│ 📰 Recent Sentiment: Bullish (0.78/1.0 from 47 articles)       │
│                                                                 │
│ Sources:                                                        │
│ [1] NVDA 10-K 2024  [2] AMD 10-K 2024  [3] INTC 10-K 2024     │
│ [4] Yahoo Finance   [5] Google News (last 7 days)              │
└─────────────────────────────────────────────────────────────────┘
```

### Demo Points to Highlight
- ✅ Multiple agents working in parallel
- ✅ Real-time data integration
- ✅ Quantitative + qualitative analysis combined
- ✅ Clear source attribution

---

## Demo 3: Investment Thesis Generator (5 minutes)

### Live Demo Steps

**Step 1: Request Full Analysis**
```
Query: "Generate a complete investment thesis for Microsoft including 
        bull and bear cases, target price, and key catalysts."
```

**Step 2: Show Progress**
```
Progress Panel:
┌─────────────────────────────────────────────────────────────────┐
│ 📝 Generating Investment Thesis for MSFT                        │
│                                                                 │
│ [████████████████████░░░░░░░░░░] 65%                           │
│                                                                 │
│ ✓ Company Overview                                              │
│ ✓ Financial Analysis                                            │
│ ✓ Competitive Position                                          │
│ → Valuation Model                                               │
│ ○ Risk Assessment                                               │
│ ○ Bull/Bear Cases                                               │
│ ○ Final Recommendation                                          │
└─────────────────────────────────────────────────────────────────┘
```

**Step 3: Display Full Report**
```
Generated Report (downloadable as PDF):
┌─────────────────────────────────────────────────────────────────┐
│ MICROSOFT CORPORATION (MSFT)                                    │
│ Investment Thesis Report                                        │
│ Generated: January 6, 2026                                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ EXECUTIVE SUMMARY                                               │
│ Rating: BUY | Target: $485 | Upside: 18%                       │
│                                                                 │
│ Microsoft represents a compelling opportunity in enterprise     │
│ cloud and AI infrastructure with durable competitive moats...  │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│ BULL CASE ($550 | +34%)                                        │
│ • Azure AI services accelerate beyond expectations              │
│ • Copilot monetization drives Office 365 ARPU +20%             │
│ • Gaming division reaches profitability                        │
│                                                                 │
│ BEAR CASE ($350 | -15%)                                        │
│ • Enterprise cloud spending slowdown                            │
│ • Regulatory action on Activision integration                  │
│ • AI competition erodes margins                                 │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│ KEY CATALYSTS                                                   │
│ 📅 Q2 Earnings: Jan 28, 2026                                   │
│ 📅 Build Conference: May 2026                                  │
│ 📅 Windows 12 Launch: H2 2026                                  │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│ [Download PDF] [Export to Notion] [Share]                      │
└─────────────────────────────────────────────────────────────────┘
```

### Demo Points to Highlight
- ✅ Professional-grade output
- ✅ Comprehensive coverage
- ✅ Actionable recommendations
- ✅ Export capabilities

---

## Demo 4: Real-time Alerts (3 minutes)

### Show Alert Dashboard
```
Query: "Show me my watchlist alerts"

Alert Dashboard:
┌─────────────────────────────────────────────────────────────────┐
│ 🔔 Active Alerts                                                │
│                                                                 │
│ ⚡ CRITICAL - 2 hours ago                                       │
│ TSLA filed 8-K: Executive departure announced                  │
│ Impact: High | Sentiment: Negative (-0.65)                     │
│ [View Filing] [Analyze Impact]                                 │
│                                                                 │
│ 📰 NEWS - 45 minutes ago                                       │
│ AAPL: Goldman upgrades to Buy, $250 PT                         │
│ Impact: Medium | Sentiment: Positive (+0.72)                   │
│ [Read Article] [Compare to Consensus]                          │
│                                                                 │
│ 📊 EARNINGS - Tomorrow                                          │
│ MSFT Q2 2026 Earnings Call                                     │
│ Estimated EPS: $3.12 | Whisper: $3.18                          │
│ [Set Reminder] [Generate Preview]                              │
└─────────────────────────────────────────────────────────────────┘
```

---

## Backup Demo Scenarios

### If Live APIs Fail
Pre-cached responses for:
- AAPL earnings analysis
- NVDA valuation comparison
- MSFT investment thesis

### If Time Runs Short
Skip to Investment Thesis Generator - most impressive single demo

### Technical Difficulties
Have screen recordings of each demo scenario ready

---

## Demo Data Preparation Checklist

### Documents to Pre-download
- [ ] AAPL 10-K 2024 (from SEC EDGAR)
- [ ] MSFT 10-K 2024
- [ ] NVDA 10-K 2024
- [ ] AMD 10-K 2024
- [ ] INTC 10-K 2024
- [ ] Sample earnings call transcript (AAPL)
- [ ] Sample investor presentation (with charts)

### API Keys to Configure
- [ ] Vertex AI / Gemini API
- [ ] Alpha Vantage API key
- [ ] FRED API key
- [ ] Google Cloud project setup

### Test Queries to Validate
```python
test_queries = [
    "What was Apple's iPhone revenue last quarter?",
    "Compare NVDA and AMD gross margins",
    "What are the main risk factors for TSLA?",
    "Generate investment thesis for GOOGL",
    "Analyze sentiment for MSFT news this week"
]
```

