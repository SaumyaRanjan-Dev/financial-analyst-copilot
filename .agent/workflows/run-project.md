---
description: how to run the financial analyst copilot project
---

# Running the Financial Analyst Co-Pilot

Follow these steps to start all components of the system.

## 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

## 2. Set Up Environment Variables
Ensure you have set your Google Cloud Project ID:
```powershell
$env:GOOGLE_CLOUD_PROJECT = "your-project-id"
```

## 3. Run Everything
Execute the provided startup script:
// turbo
```powershell
./run_project.ps1
```

Or manually in separate terminals:
- **Orchestrator**: `python agents/orchestrator/agent.py`
- **Document Agent**: `python agents/document_agent/agent.py`
- **Market Data Agent**: `python agents/market_data_agent/agent.py`
- **Sentiment Agent**: `python agents/sentiment_agent/agent.py`
- **Risk Agent**: `python agents/risk_agent/agent.py`
- **Report Agent**: `python agents/report_agent/agent.py`
- **Backend API**: `python backend/main.py`
- **Streamlit Frontend**: `streamlit run frontend/app.py`
