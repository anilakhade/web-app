import json
import logging
from pathlib import Path

from kiteconnect import KiteConnect
from django.conf import settings

from services.supabase_service import SupabaseService


class ZerodhaAuthService:
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

        self.api_key = settings.ZERODHA_API_KEY
        self.api_secret = settings.ZERODHA_API_SECRET

        self.kite = KiteConnect(api_key=self.api_key)

        self.token_file = Path(settings.BASE_DIR) / "core" / "token_store.json"

        self.access_token_loaded = False

        self.supabase = None

        self._load_access_token()

    def get_login_url(self) -> str:
        self.logger.info("Generating Zerodha login URL")
        return self.kite.login_url()

    def generate_access_token(self, request_token: str) -> dict:
        self.logger.info("Generating access token")

        data = self.kite.generate_session(
            request_token=request_token,
            api_secret=self.api_secret
        )

        access_token = data["access_token"]

        self._save_token(access_token)
        self.kite.set_access_token(access_token)
        self.access_token_loaded = True

        self._init_supabase()

        return {"access_token": access_token}

    def is_authenticated(self) -> bool:
        if not self.access_token_loaded:
            return False

        try:
            self.kite.profile()
            return True
        except Exception:
            return False

    def _save_token(self, access_token: str):
        self.logger.info("Saving access token to file")

        with open(self.token_file, "w") as f:
            json.dump({"access_token": access_token}, f)

    def _load_access_token(self):
        if not self.token_file.exists():
            self.logger.warning("Token file not found")
            return

        try:
            with open(self.token_file, "r") as f:
                data = json.load(f)

            access_token = data.get("access_token")

            if access_token:
                self.kite.set_access_token(access_token)
                self.access_token_loaded = True
                self.logger.info("Access token loaded from file")

                self._init_supabase()

        except Exception as e:
            self.logger.error(f"Failed to load token: {e}")

    def _init_supabase(self):
        try:
            self.supabase = SupabaseService()
            self.supabase.get_client()
            self.logger.info("Supabase initialized after Zerodha auth")
        except Exception as e:
            self.logger.error(f"Supabase init failed: {e}")
