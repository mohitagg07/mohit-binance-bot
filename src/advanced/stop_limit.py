import logging
from binance.enums import *

logger = logging.getLogger(__name__)

class StopLimitOrder:
    """Handles STOP-LIMIT orders for Binance Futures Testnet."""

    def __init__(self, client):
        self.client = client

    def place_order(self, symbol: str, side: str, quantity: float, stop_price: float, limit_price: float):
        """Place a stop-limit order."""
        try:
            logger.info(
                f"Placing STOP-LIMIT order: {side} {quantity} {symbol} STOP={stop_price} LIMIT={limit_price}"
            )
            order = self.client.futures_create_order(
                symbol=symbol,
                side=SIDE_BUY if side.upper() == "BUY" else SIDE_SELL,
                type=ORDER_TYPE_STOP,
                quantity=quantity,
                price=limit_price,
                stopPrice=stop_price,
                timeInForce=TIME_IN_FORCE_GTC,
            )
            logger.info(f"Stop-limit order response: {order}")
            return order
        except Exception as e:
            logger.error(f"Error placing stop-limit order: {e}")
            return {"error": str(e)}
