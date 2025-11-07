import yfinance as yf
from crewai_tools import tool


@tool("Get Stock Financial Data")
def get_financial_data(ticker: str) -> dict:
    """
    Gets key financial data for a given stock ticker.
    This includes sector, P/E ratios, revenue growth,
    and analyst recommendations.
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info

        financial_data = {
            "companyName": info.get("longName"),
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "marketCap": info.get("marketCap"),
            "forwardPE": info.get("forwardPE"),
            "trailingPE": info.get("trailingPE"),
            "revenueGrowth": info.get("revenueGrowth"),
            "recommendation": info.get("recommendationKey"),
            "52WeekHigh": info.get("fiftyTwoWeekHigh"),
            "52WeekLow": info.get("fiftyTwoWeekLow")
        }

        # Return as a string so the LLM can easily read it
        return str(financial_data)

    except Exception as e:
        return f"Error retrieving data for ticker {ticker}: {str(e)}"