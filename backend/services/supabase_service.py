import logging
from supabase import create_client
from django.conf import settings


class SupabaseService:
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

        self.url = settings.SUPABASE_URL
        self.key = settings.SUPABASE_KEY

        self.client = None
        self._connect()

    def _connect(self):
        try:
            self.client = create_client(self.url, self.key)
            self.logger.info("Supabase connected successfully")
        except Exception as e:
            self.logger.error(f"Supabase connection failed: {e}")

    def get_client(self):
        return self.client
