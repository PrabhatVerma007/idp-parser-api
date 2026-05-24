import logging
import os

# CREATE LOGS FOLDER IF NOT EXISTS
os.makedirs("logs", exist_ok=True)

# LOGGER CONFIGURATION
logging.basicConfig(
    level=logging.INFO,

    format="""
%(asctime)s
%(levelname)s
%(message)s
""",

    handlers=[
        logging.FileHandler(
            "logs/idp_system.log"
        ),

        logging.StreamHandler()
    ]
)

logger = logging.getLogger("idp_logger")