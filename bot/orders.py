from bot.logging_config import logger
from binance.exceptions import BinanceAPIException, BinanceOrderException


class OrderManager:
    def __init__(self, client):
        self.client = client.client

    def place_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None
    ):
        try:
            logger.info(
                f"Placing {order_type} order | "
                f"Symbol={symbol} | Side={side} | Qty={quantity}"
            )

            params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity,
            }

            # LIMIT order specific params
            if order_type.upper() == "LIMIT":
                if price is None:
                    raise ValueError(
                        "Price is required for LIMIT orders"
                    )

                params["price"] = price
                params["timeInForce"] = "GTC"

            # Place order
            response = self.client.futures_create_order(**params)

            logger.info(f"Order Success Response: {response}")

            return {
                "orderId": response.get("orderId"),
                "symbol": response.get("symbol"),
                "status": response.get("status"),
                "side": response.get("side"),
                "type": response.get("type"),
                "price": response.get("price"),
                "executedQty": response.get("executedQty"),
            }

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e}")
            raise Exception(f"Binance API Error: {e}")

        except BinanceOrderException as e:
            logger.error(f"Order Error: {e}")
            raise Exception(f"Order Error: {e}")

        except ValueError as e:
            logger.error(f"Validation Error: {e}")
            raise Exception(f"Validation Error: {e}")

        except Exception as e:
            logger.error(f"Unexpected Error: {e}")
            raise Exception(f"Unexpected Error: {e}")