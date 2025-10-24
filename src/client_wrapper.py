import logging
from binance.client import Client
from binance.enums import *

logger = logging.getLogger(__name__)

class BinanceTestnetClient:
    """Wrapper for Binance Futures Testnet connection and base operations."""

    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet

        # Force the client into Futures mode and set testnet URL explicitly
        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logger.info(f"✅ Binance Futures Client initialized (testnet={self.testnet})")

    def get_account_balance(self):
        try:
            balance = self.client.futures_account_balance()
            logger.info("Fetched account balance.")
            return balance
        except Exception as e:
            logger.error(f"Error fetching balance: {e}")
            raise
