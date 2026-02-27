from typing import Callable
import logging
from datetime import datetime


from fastapi import FastAPI, Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger(__name__)

class ClickerLogMiddleware(BaseHTTPMiddleware):
    """Middleware for logging redirected users"""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """
        Process the request, log timing and status code.
        
        Args:
            request: The incoming request
            call_next: The next middleware or route handler
            
        Returns:
            The response from the next middleware or route
        """
        if not request.url.path.startswith("/api"):
            client_host = request.client.host if request.client else "unknown"
            timestamp = datetime.utcnow().isoformat()
            logger.info(f"[WEB] {timestamp} - {client_host} - {request.method} {request.url.path}")
        response: Response = await call_next(request)
        return response

def setup_clicker_log_middleware(app: FastAPI) -> None:
    """
    Set up logging middleware for the application.
    
    Args:
        app: FastAPI application instance
    """
    app.add_middleware(ClickerLogMiddleware)
