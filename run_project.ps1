# Start all agents in background (simple simulation)
Start-Process python -ArgumentList "agents/orchestrator/agent.py"
Start-Process python -ArgumentList "agents/document_agent/agent.py"
Start-Process python -ArgumentList "agents/market_data_agent/agent.py"
Start-Process python -ArgumentList "agents/sentiment_agent/agent.py"
Start-Process python -ArgumentList "agents/risk_agent/agent.py"
Start-Process python -ArgumentList "agents/report_agent/agent.py"

# Start Backend
Start-Process python -ArgumentList "backend/main.py"

# Start Frontend
streamlit run frontend/app.py
