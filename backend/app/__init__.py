from core.logging_config import setup_logging
from services.instrument_service import InstrumentService

setup_logging()

# Initialize instrument service on startup
instrument_service = InstrumentService()
