import logging
import sys

def setup_logging():
    """Configures and returns a logger that writes to both console and file."""
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)

    # Prevent adding multiple handlers if called multiple times
    if not logger.handlers:
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(name)s - %(message)s')

        # File Handler (logs to file)
        file_handler = logging.FileHandler('trading_bot.log')
        file_handler.setFormatter(formatter)

        # Console Handler (prints to terminal)
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
    return logger