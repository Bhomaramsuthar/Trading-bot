import os
from binance.client import Client
from binance.enums import *
from dotenv import load_dotenv
import logging

# Load environment variables from the .env file
load_dotenv()

logger = logging.getLogger(__name__)

def get_binance_client() -> Client:
    """
    Initializes and returns the Binance client configured for the Futures Testnet.
    """
    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_SECRET_KEY")

    if not api_key or not api_secret:
        logger.error("API keys not found. Please check your .env file.")
        raise ValueError("Missing Binance Testnet API credentials.")

    try:
        # Initialize the client
        client = Client(api_key, api_secret, testnet=True)
        
        # Explicitly set the base URL for the Futures testnet
        client.API_URL = 'https://testnet.binancefuture.com/fapi'
        
        logger.info("Binance Testnet client initialized successfully.")
        return client
    
    except Exception as e:
        logger.error(f"Failed to initialize Binance client: {e}")
        raise