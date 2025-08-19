from starlette.middleware.base import BaseHTTPMiddleware
import time
import logging

# Configure logging to a file
logging.basicConfig(filename="app.log", level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start_time = time.time()

        # Log request
        logging.info(f"Request: {request.method} {request.url}")

        response = await call_next(request)

        process_time = (time.time() - start_time) * 1000
        logging.info(f"Response status: {response.status_code} ({process_time:.2f}ms)")

        return response
