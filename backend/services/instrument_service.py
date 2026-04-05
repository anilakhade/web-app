import csv
import logging
from pathlib import Path

from kiteconnect import KiteConnect
from django.conf import settings


class InstrumentService:
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

        self.kite = KiteConnect(api_key=settings.ZERODHA_API_KEY)

        self.file_path = Path(settings.BASE_DIR) / "core" / "instruments.csv"

        self.instruments = {}

        self._load_or_fetch()

    def _load_or_fetch(self):
        if self.file_path.exists():
            self.logger.info("Loading instruments from file")
            self._load_from_file()
        else:
            self.logger.info("Fetching instruments from Zerodha")
            self._fetch_and_store()
            self._load_from_file()

    def _fetch_and_store(self):
        try:
            instruments = self.kite.instruments()

            with open(self.file_path, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=instruments[0].keys())
                writer.writeheader()
                writer.writerows(instruments)

            self.logger.info("Instruments saved to file")

        except Exception as e:
            self.logger.error(f"Failed to fetch instruments: {e}")

    def _load_from_file(self):
        try:
            with open(self.file_path, "r") as f:
                reader = csv.DictReader(f)

                for row in reader:
                    key = row["tradingsymbol"]
                    self.instruments[key] = row

            self.logger.info(f"Loaded {len(self.instruments)} instruments")

        except Exception as e:
            self.logger.error(f"Failed to load instruments: {e}")

    def get_instrument(self, tradingsymbol: str):
        return self.instruments.get(tradingsymbol)

    def search(self, query: str):
        result = []

        for symbol, data in self.instruments.items():
            if query.upper() in symbol:
                result.append(data)

        return result[:20]
