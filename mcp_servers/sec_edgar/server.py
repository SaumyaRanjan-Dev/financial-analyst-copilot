from mcp.server import Server
from mcp.types import Tool, TextContent
import httpx
from typing import List, Dict, Any

app = Server("sec-edgar-mcp")

SEC_BASE_URL = "https://data.sec.gov"
HEADERS = {"User-Agent": "FinancialCopilot/1.0 (contact@example.com)"}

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

@app.tool()
async def get_company_filings(
    ticker: str,
    filing_type: str = "10-K",
    count: int = 5
) -> List[Dict[str, Any]]:
    """
    Retrieve SEC filings for a company.
    """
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

if __name__ == "__main__":
    import asyncio
    # Simple runner for the server
    asyncio.run(app.run())
