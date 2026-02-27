import time
from typing import Callable
import logging

from fastapi import FastAPI, Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger(__name__)

class ResponseTimeMiddleware(BaseHTTPMiddleware):
    """Middleware for logging requests and responses"""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """
        Process the request, log timing and status code.
        
        Args:
            request: The incoming request
            call_next: The next middleware or route handler
            
        Returns:
            The response from the next middleware or route
        """
        start_time = time.time()
        
        method = request.method
        url = str(request.url)
        
        logger.info(f"Request: {method} {url}")
        
        try:
            response = await call_next(request)
            process_time = time.time() - start_time
            logger.info(
                f"Response: {method} {url} - Status: {response.status_code} - "
                f"Completed in {process_time:.4f}s"
            )
            response.headers["X-Process-Time"] = str(process_time)
            
            return response
        except Exception as e:
            process_time = time.time() - start_time
            logger.error(
                f"Error: {method} {url} - Error: {str(e)} - "
                f"Terminated in {process_time:.4f}s"
            )
            raise

def setup_response_time_middleware(app: FastAPI) -> None:
    """
    Set up logging middleware for the application.
    
    Args:
        app: FastAPI application instance
    """
    app.add_middleware(ResponseTimeMiddleware)