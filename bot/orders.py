from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import setup_logging

logger = setup_logging()

def place_order(client: Client, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    """Places a Market, Limit, or Stop-Market order on Binance Futures."""
    logger.info(f"Preparing {order_type.upper()} {side.upper()} order for {quantity} {symbol.upper()}...")
    
    try:
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
        }

        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"
            
        if order_type.upper() == "STOP_MARKET":
            params["stopPrice"] = stop_price

        logger.info(f"Sending API request with params: {params}")
        response = client.futures_create_order(**params)
        logger.info(f"Order successful! API Response: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: Status {e.status_code} - {e.message}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Network Error: Could not reach Binance API. Details: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise