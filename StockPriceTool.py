import requests
# pyrefly: ignore [missing-import]
from adk.tools import BaseTool


class StockPriceTool(BaseTool):
    name = "stock_price"
    description = (
        "Fetches the latest stock price and key quote data for a given ticker symbol "
        "using the Alpha Vantage API."
    )

    # Set a default API key; users can override by passing api_key at call time
    # or by subclassing and setting ALPHA_VANTAGE_API_KEY.
    DEFAULT_API_KEY = "demo"
    BASE_URL = "https://www.alphavantage.co/query"

    def get_schema(self) -> dict:
        return {
            "type": "object",
            "properties": {
                "symbol": {
                    "type": "string",
                    "description": (
                        "The stock ticker symbol to look up (e.g. 'AAPL', 'MSFT', 'GOOGL')."
                    ),
                },
                "api_key": {
                    "type": "string",
                    "description": (
                        "Optional. Your Alpha Vantage API key. "
                        "Defaults to the 'demo' key (limited to IBM symbol). "
                        "Get a free key at https://www.alphavantage.co/support/#api-key"
                    ),
                },
            },
            "required": ["symbol"],
        }

    def execute(self, symbol: str, api_key: str = None) -> dict:
        """Fetch the latest global quote for the given stock symbol.

        Args:
            symbol: The ticker symbol (e.g. "AAPL").
            api_key: Alpha Vantage API key. Falls back to DEFAULT_API_KEY if omitted.

        Returns:
            A dict with price, change, change_percent, volume, and latest_trading_day.

        Raises:
            ValueError: If the API returns an error or the symbol is not found.
            requests.HTTPError: If the HTTP request itself fails.
        """
        key = api_key or self.DEFAULT_API_KEY

        params = {
            "function": "GLOBAL_QUOTE",
            "symbol": symbol.upper(),
            "apikey": key,
        }

        response = requests.get(self.BASE_URL, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        # Alpha Vantage wraps results under "Global Quote"
        quote = data.get("Global Quote", {})

        if not quote:
            # Could be a rate-limit note or invalid symbol
            note = data.get("Note") or data.get("Information") or "Unknown error."
            raise ValueError(f"No quote data returned for '{symbol}'. API message: {note}")

        return {
            "symbol": quote.get("01. symbol"),
            "price": float(quote.get("05. price", 0)),
            "open": float(quote.get("02. open", 0)),
            "high": float(quote.get("03. high", 0)),
            "low": float(quote.get("04. low", 0)),
            "volume": int(quote.get("06. volume", 0)),
            "latest_trading_day": quote.get("07. latest trading day"),
            "previous_close": float(quote.get("08. previous close", 0)),
            "change": float(quote.get("09. change", 0)),
            "change_percent": quote.get("10. change percent"),
        }

