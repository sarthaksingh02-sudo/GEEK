import yfinance as yf
import pandas as pd
from config import STOCKS, PERIOD

def fetch_stock_data():
    stock_data = {}

    for stock in STOCKS:
        data = yf.download(stock, period=PERIOD)

        if data.empty:
            print(f"Warning: No data for {stock}")
        else:
            # If multi-index columns exist, flatten them completely
            if isinstance(data.columns, pd.MultiIndex):
                data.columns = [col[0] for col in data.columns]

            data = data.reset_index()

            stock_data[stock] = data

    return stock_data