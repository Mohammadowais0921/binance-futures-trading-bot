from binance.client import Client
from binance.enums import (
    FUTURE_ORDER_TYPE_MARKET,
    FUTURE_ORDER_TYPE_LIMIT,
    TIME_IN_FORCE_GTC,
)
from binance.exceptions import BinanceAPIException, BinanceOrderException

from bot.client import BinanceClient
from bot.logging_config import logger


class OrderManager:
    """
    Handles all order-related operations for Binance Futures Testnet.
    """

    def __init__(self):
        self.client: Client = BinanceClient().get_client()

    def format_response(self, response):
        """
        Returns only the useful fields from Binance response.
        """

        return {
            "orderId": response.get("orderId"),
            "symbol": response.get("symbol"),
            "status": response.get("status"),
            "side": response.get("side"),
            "type": response.get("type"),
            "origQty": response.get("origQty"),
            "executedQty": response.get("executedQty"),
            "price": response.get("price"),
            "clientOrderId": response.get("clientOrderId"),
        }

    def place_market_order(self, symbol: str, side: str, quantity: float):
        """
        Place a MARKET order.
        """

        try:

            logger.info(
                f"Placing MARKET Order | Symbol={symbol} | Side={side} | Quantity={quantity}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type=FUTURE_ORDER_TYPE_MARKET,
                quantity=quantity,
            )

            logger.info(
                f"Market Order Successful | Order ID={response['orderId']}"
            )

            return self.format_response(response)

        except BinanceAPIException as error:

            logger.error(f"Binance API Error : {error}")
            raise

        except BinanceOrderException as error:

            logger.error(f"Binance Order Error : {error}")
            raise

        except Exception as error:

            logger.error(f"Unexpected Error : {error}")
            raise

    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
    ):
        """
        Place a LIMIT order.
        """

        try:

            logger.info(
                f"Placing LIMIT Order | Symbol={symbol} | Side={side} | Quantity={quantity} | Price={price}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type=FUTURE_ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC,
            )

            logger.info(
                f"Limit Order Created | Order ID={response['orderId']}"
            )

            return self.format_response(response)

        except BinanceAPIException as error:

            logger.error(f"Binance API Error : {error}")
            raise

        except BinanceOrderException as error:

            logger.error(f"Binance Order Error : {error}")
            raise

        except Exception as error:

            logger.error(f"Unexpected Error : {error}")
            raise