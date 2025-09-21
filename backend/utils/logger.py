# backend/utils/logger.py

import logging

# Configure basic logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
)

# Global project logger
logger = logging.getLogger("campus_admin")
