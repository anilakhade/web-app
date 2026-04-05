import logging


class HealthService:
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    def get_status(self) -> dict:
        self.logger.info("Health check requested")

        return {
            "status": "ok",
            "message": "Backend running"
        }
