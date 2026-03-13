import time
import logging
from flask import request

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def log_request_info():
    """
    Middleware/hook to log request details.
    """
    # TODO: implement detailed logging
    # method, path, response status, request time
    pass
