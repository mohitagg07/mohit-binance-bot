import logging
from binance.enums import *

logger = logging.getLogger(__name__)

class MarketOrder:
    """Handles simple market orders for Binance Futures Testnet."""

    def __init__(self, client):
        self.client = client

    def place_order(self, symbol: str, side: str, quantity: float):
        """Place a MARKET order on Binance Futures Testnet."""
        try:
            logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=SIDE_BUY if side.upper() == "BUY" else SIDE_SELL,
                type=ORDER_TYPE_MARKET,
                quantity=quantity,
            )

            # --- Success Response ---
            if "orderId" in order:
                msg = (
                    f"✅ MARKET order placed successfully!\n"
                    f"Symbol: {symbol}\n"
                    f"Side: {side}\n"
                    f"Quantity: {quantity}\n"
                    f"Order ID: {order['orderId']}\n"
                    f"Status: {order.get('status', 'UNKNOWN')}"
                )
                print(msg)
                logger.info(msg)
            else:
                msg = f"⚠️ Unexpected response: {order}"
                print(msg)
                logger.warning(msg)

            return order

        except Exception as e:
            # --- Error Handling ---
            msg = f"❌ Error placing MARKET order: {e}"
            print(msg)
            logger.error(msg)
            return {"error": str(e)}
