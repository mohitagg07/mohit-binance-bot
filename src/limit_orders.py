import logging
from binance.enums import *

logger = logging.getLogger(__name__)

class LimitOrder:
    """Handles LIMIT orders for Binance Futures Testnet."""

    def __init__(self, client):
        self.client = client

    def place_order(self, symbol: str, side: str, quantity: float, price: float):
        """Place a limit order on Binance Futures Testnet."""
        try:
            logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=SIDE_BUY if side.upper() == "BUY" else SIDE_SELL,
                type=ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC,
            )
            logger.info(f"Limit order response: {order}")
            return order
        except Exception as e:
            logger.error(f"Error placing limit order: {e}")
            return {"error": str(e)}
