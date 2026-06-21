from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
import requests

search_tool = DuckDuckGoSearchRun()


@tool
def calculator(expression: str) -> str:
    """
    Evaluate a mathematical expression.
    """

    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {str(e)}"


@tool
def stock_predictor(symbol: str) -> str:
    """
    Get stock prediction for a stock symbol.
    Example: TSLA, AAPL, MSFT
    """

    try:

        url = f"https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol=IBM&interval=5min&apikey=6HGH6NKSDWZ0JARL"

        response = requests.get(url)

        return response.text

    except Exception as e:

        return f"API Error: {str(e)}"


TOOLS = [
    search_tool,
    calculator,
    stock_predictor
]