#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import datetime
from nsepython import index_history
import talib
import pandas as pd

def find_rsi_entry_points(symbol, start_date, end_date, rsi_period=14, rsi_oversold=30):
    """
    Finds entry points for a given symbol based on the RSI indicator.

    Args:
        symbol (str): The stock symbol to analyze.
        start_date (datetime.date): The start date for historical data.
        end_date (datetime.date): The end date for historical data.
        rsi_period (int): The period for RSI calculation.
        rsi_oversold (int): The RSI level to consider as oversold.

    Returns:
        pandas.DataFrame: A DataFrame containing the dates of potential entry points.
    """
    # Fetch historical data
    start_str = start_date.strftime('%d-%m-%Y')
    end_str = end_date.strftime('%d-%m-%Y')
    data = index_history(symbol, start_date=start_str, end_date=end_str)

    if data.empty:
        print(f"No data found for symbol {symbol} in the given date range.")
        return pd.DataFrame()

    # The column name for closing price is 'CLOSE' in nsepython for index data
    # and it is a string. So we need to convert it to numeric
    data['Close'] = pd.to_numeric(data['CLOSE'])

    # Calculate RSI
    data['RSI'] = talib.RSI(data['Close'], timeperiod=rsi_period)

    # Identify entry points (when RSI crosses below the oversold level)
    data['Signal'] = (data['RSI'] < rsi_oversold) & (data['RSI'].shift(1) >= rsi_oversold)

    entry_points = data[data['Signal']]

    return entry_points

if __name__ == "__main__":
    # Define parameters
    symbol = "NIFTY 50"
    start_date = datetime.date(2023, 1, 1)
    end_date = datetime.date(2024, 1, 1)

    # Find and print entry points
    entry_points = find_rsi_entry_points(symbol, start_date, end_date)

    if not entry_points.empty:
        print(f"Potential RSI-based entry points for {symbol} between {start_date} and {end_date}:")
        print(entry_points[['Close', 'RSI']])
    else:
        print(f"No RSI-based entry points found for {symbol} between {start_date} and {end_date}.")
