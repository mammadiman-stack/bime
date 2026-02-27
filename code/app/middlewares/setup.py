from fastapi import FastAPI

from app.middlewares.cors import setup_cors_middleware
from app.middlewares.response_time import setup_response_time_middleware
from app.middlewares.clicker_log import setup_clicker_log_middleware


def setup_middlewares(app: FastAPI) -> None:
    """
    Set up all middlewares for the application.
    
    Args:
        app: FastAPI application instance
    """
    setup_cors_middleware(app)
    
    setup_response_time_middleware(app)
    
    setup_clicker_log_middleware(app)