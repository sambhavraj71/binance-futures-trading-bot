import os
import time

from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException
from requests.exceptions import ConnectionError

load_dotenv()


class BinanceFuturesClient:
    def __init__(self):
        try:
            api_key = os.getenv("BINANCE_API_KEY")
            api_secret = os.getenv("BINANCE_API_SECRET")

            if not api_key or not api_secret:
                raise ValueError(
                    "API Key or Secret Key missing in .env file"
                )

            self.client = Client(
                api_key=api_key,
                api_secret=api_secret
            )

            # Binance Futures Testnet URL
            self.client.FUTURES_URL = (
                "https://testnet.binancefuture.com/fapi"
            )

            # Sync server time
            server_time = self.client.get_server_time()
            self.client.timestamp_offset = (
                server_time["serverTime"] - int(time.time() * 1000)
            )

            print(
                "Connected to Binance Futures Testnet Successfully"
            )

        except BinanceAPIException as e:
            print(f"Binance API Error: {e}")

        except ConnectionError as e:
            print(f"Network Error: {e}")

        except Exception as e:
            print(f"Initialization Error: {e}")