from binance.client import Client
from dotenv import load_dotenv
import os


class BinanceClient:
    """
    Creates and returns a Binance Futures Testnet client.
    """

    def __init__(self):
        load_dotenv()

        self.api_key = os.getenv("API_KEY")
        self.api_secret = os.getenv("API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError(
                "API_KEY or API_SECRET is missing. Check your .env file."
            )

        self.client = Client(
            api_key=self.api_key,
            api_secret=self.api_secret,
            testnet=True
        )

    def get_client(self):
        return self.client