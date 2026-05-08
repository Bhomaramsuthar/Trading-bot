import typer
from bot.client import get_binance_client
from bot.orders import place_order
from bot.validators import validate_order_input
from bot.logging_config import setup_logging

app = typer.Typer(help="Binance Futures Testnet Trading Bot")
logger = setup_logging()

@app.command()
def trade(
    symbol: str = typer.Argument(..., help="Trading pair (e.g., BTCUSDT)"),
    side: str = typer.Argument(..., help="BUY or SELL"),
    order_type: str = typer.Argument(..., help="MARKET, LIMIT, or STOP_MARKET"),
    quantity: float = typer.Argument(..., help="Amount of the asset to trade"),
    price: float = typer.Option(None, "--price", "-p", help="Target price (Required for LIMIT)"),
    stop_price: float = typer.Option(None, "--stop-price", "-s", help="Trigger price (Required for STOP_MARKET)")
):
    """Execute trades on the Binance Futures Testnet."""
    try:
        validate_order_input(symbol, side, order_type, quantity, price, stop_price)
        
        typer.secho(f"\n[REQUEST SUMMARY]", fg=typer.colors.CYAN, bold=True)
        typer.echo(f"Action: Place {order_type.upper()} {side.upper()} order")
        typer.echo(f"Symbol: {symbol.upper()} | Quantity: {quantity}")
        if price: typer.echo(f"Price: {price}")
        if stop_price: typer.echo(f"Stop Price: {stop_price}")
        typer.echo("-" * 30)

        client = get_binance_client()
        response = place_order(client, symbol, side, order_type, quantity, price, stop_price)
        
        typer.secho("\n[SUCCESS] Order executed successfully!", fg=typer.colors.GREEN, bold=True)
        typer.echo(f"Order ID:     {response.get('orderId')}")
        typer.echo(f"Status:       {response.get('status')}")

    except Exception as e:
        typer.secho(f"\n[FAILED] Order execution failed.", fg=typer.colors.RED, bold=True)
        typer.echo(f"Reason: {e}")

if __name__ == "__main__":
    app()