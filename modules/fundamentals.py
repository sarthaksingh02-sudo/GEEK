import yfinance as yf

def fetch_fundamentals(ticker_symbol):
    ticker = yf.Ticker(ticker_symbol)
    info = ticker.info

    fundamentals = {
        "company": ticker_symbol,
        "market_cap": info.get("marketCap"),
        "pe_ratio": info.get("trailingPE"),
        "profit_margin": info.get("profitMargins"),
        "roe": info.get("returnOnEquity"),
        "revenue_growth": info.get("revenueGrowth"),
        "ebitda": info.get("ebitda"),
        "total_revenue": info.get("totalRevenue"),
        "sector": info.get("sector"),
        "country": info.get("country"),
    }

    return fundamentals