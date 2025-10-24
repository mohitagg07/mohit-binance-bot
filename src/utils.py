import logging

def setup_logging():
    """Configure logging for the entire bot."""
    logging.basicConfig(
        filename="bot.log",
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    logging.info("Bot log initialized.")
