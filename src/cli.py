import click
from dotenv import load_dotenv
import os
from src.client_wrapper import BinanceTestnetClient
from src.market_orders import MarketOrder
from src.limit_orders import LimitOrder
from src.advanced.stop_limit import StopLimitOrder
from src.utils import setup_logging

# Load environment variables and setup logging
load_dotenv()
setup_logging()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

@click.group()
def cli():
    """Binance Futures Trading CLI"""
    pass

@cli.command()
@click.argument("symbol")
@click.argument("side")
@click.argument("quantity")
def market(symbol, side, quantity):
    """Place a MARKET order"""
    client = BinanceTestnetClient(API_KEY, API_SECRET).client
    order = MarketOrder(client)
    click.echo(order.place_order(symbol, side, quantity))

@cli.command()
@click.argument("symbol")
@click.argument("side")
@click.argument("quantity")
@click.argument("price")
def limit(symbol, side, quantity, price):
    """Place a LIMIT order"""
    client = BinanceTestnetClient(API_KEY, API_SECRET).client
    order = LimitOrder(client)
    click.echo(order.place_order(symbol, side, quantity, price))

@cli.command()
@click.argument("symbol")
@click.argument("side")
@click.argument("quantity")
@click.argument("stop_price")
@click.argument("limit_price")
def stoplimit(symbol, side, quantity, stop_price, limit_price):
    """Place a STOP-LIMIT order"""
    client = BinanceTestnetClient(API_KEY, API_SECRET).client
    order = StopLimitOrder(client)
    click.echo(order.place_order(symbol, side, quantity, stop_price, limit_price))

@cli.command()
def interactive():
    """Interactive CLI mode"""
    click.echo("Welcome to Binance Trading Bot!")
    symbol = click.prompt("Enter Symbol (e.g. BTCUSDT)")
    side = click.prompt("Enter Side (BUY/SELL)")
    qty = click.prompt("Enter Quantity")
    order_type = click.prompt("Order Type (market/limit/stoplimit)")

    if order_type.lower() == "market":
        os.system(f"python -m src.cli market {symbol} {side} {qty}")

if __name__ == "__main__":
    cli()
